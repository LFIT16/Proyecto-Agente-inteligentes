"""Interfaz web local de ConciliaQR (Starlette + Uvicorn).

Permite subir 10 archivos Excel de locales + 1 archivo Excel del banco QR (o usar los de ejemplo),
ver el cruce determinista en Python, ejecutar el agente investigador en vivo (Gemini + BM25 + Guardrails),
decidir en la pausa real de HumanInTheLoopMiddleware (Aprobar / Rechazar) y descargar el Excel final con colores.
"""
from __future__ import annotations

import shutil
import sys
import time
import uuid
from pathlib import Path

import uvicorn
from langgraph.types import Command
from starlette.applications import Starlette
from starlette.responses import FileResponse, HTMLResponse, JSONResponse
from starlette.routing import Route

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from agente_concilia_qr import (  # noqa: E402
    PRECIO_IN,
    PRECIO_OUT,
    cargar_y_cruzar_excels,
    construir_agente,
    extraer_uso,
    texto_mensaje,
)

UI_HTML = ROOT / "src" / "ui_concilia_qr.html"
DOCS_DIR = ROOT / "datos_ejemplo" / "documentos_operativos"
SESIONES_DIR = ROOT / "salidas" / "sesiones_web"
SESIONES_DIR.mkdir(parents=True, exist_ok=True)

# Estado en memoria por sesión (para mantener vivo el checkpointer InMemorySaver en la pausa HITL)
SESIONES: dict[str, dict] = {}


async def index(request):
    return HTMLResponse(UI_HTML.read_text(encoding="utf-8"))


async def api_cruzar(request):
    """Recibe los N Excel de locales + 1 Excel maestro QR (o usa los 10 de ejemplo) y ejecuta el cruce en Python."""
    try:
        form = await request.form()
        usar_ejemplo = str(form.get("usar_ejemplo", "false")).lower() == "true"
        solo_lectura = str(form.get("solo_lectura", "false")).lower() == "true"

        sid = uuid.uuid4().hex[:10]
        sdir = SESIONES_DIR / sid
        loc_dir = sdir / "locales"
        loc_dir.mkdir(parents=True, exist_ok=True)

        if usar_ejemplo:
            for f in sorted((ROOT / "datos_ejemplo" / "locales").glob("*.xlsx")):
                shutil.copy2(f, loc_dir / f.name)
            excel_qr_path = sdir / "base_datos_qr.xlsx"
            shutil.copy2(ROOT / "datos_ejemplo" / "base_datos_qr.xlsx", excel_qr_path)
        else:
            archivos_locales = form.getlist("locales")
            archivo_qr = form.get("excel_qr")
            if not archivos_locales or not archivo_qr:
                return JSONResponse(
                    {"error": "Debes subir al menos un archivo Excel de local y el archivo Excel de la base de datos QR."},
                    status_code=400,
                )
            for up in archivos_locales:
                fname = Path(getattr(up, "filename", "local.xlsx")).name
                if not fname.lower().endswith(".xlsx"):
                    continue
                content = await up.read()
                (loc_dir / fname).write_bytes(content)

            qr_name = Path(getattr(archivo_qr, "filename", "base_datos_qr.xlsx")).name
            excel_qr_path = sdir / qr_name
            excel_qr_path.write_bytes(await archivo_qr.read())

        t0 = time.perf_counter()
        cruce = cargar_y_cruzar_excels(loc_dir, excel_qr_path)
        lat_py = round(time.perf_counter() - t0, 3)

        SESIONES[sid] = {
            "sid": sid,
            "sdir": sdir,
            "cruce": cruce,
            "solo_lectura": solo_lectura,
            "salida_excel": sdir / "reporte_conciliado_qr.xlsx",
            "agente": None,
            "estado_esc": None,
            "hilo": {"configurable": {"thread_id": f"web-{sid}"}},
            "t_inicio_ia": None,
        }
        return JSONResponse({
            "session_id": sid,
            "solo_lectura": solo_lectura,
            "latencia_python_s": lat_py,
            "cruce": cruce,
        })
    except Exception as e:
        return JSONResponse({"error": f"Error al procesar los Excel: {e}"}, status_code=500)


async def api_investigar(request):
    """Ejecuta el agente LangGraph en vivo sobre los descuadres y detiene en pausa HITL antes de escribir el Excel."""
    sid = request.path_params["sid"]
    ses = SESIONES.get(sid)
    if not ses:
        return JSONResponse({"error": "Sesión no encontrada. Vuelve a cargar los Excel."}, status_code=404)

    cruce = ses["cruce"]
    if not cruce["descuadres"]:
        return JSONResponse({
            "estado": "completado",
            "diagnostico": "Todos los locales conciliaron exacto en $0 COP. No se requirió invocar al modelo.",
            "archivo_listo": False,
            "metricas": {"llamadas_herramientas": 0, "tokens_entrada": 0, "tokens_salida": 0, "costo_usd": 0.0, "latencia_s": 0.0},
        })

    try:
        t0 = time.perf_counter()
        ses["t_inicio_ia"] = t0
        agente, estado_esc = construir_agente(cruce, DOCS_DIR, ses["salida_excel"], solo_lectura=ses["solo_lectura"])
        ses["agente"] = agente
        ses["estado_esc"] = estado_esc

        pedido = (
            f"Investiga todos los locales con descuadre del cruce de los {cruce['n_archivos_locales']} Excel frente a {cruce['excel_qr']}. "
            "Revisa si hay cruces entre locales y valida el catálogo de terminales y la circular 2026 con BM25. "
            + (
                "Opera en modo solo lectura y entrega el diagnóstico completo sin escribir archivos."
                if ses["solo_lectura"]
                else "Al finalizar el diagnóstico de los descuadres, llama a `generar_excel_conciliado_y_alertas` para preparar el Excel conciliado."
            )
        )

        r = agente.invoke({"messages": [{"role": "user", "content": pedido}]}, ses["hilo"])
        lat = round(time.perf_counter() - t0, 2)
        msgs = r.get("messages", [])
        tin, tout, nt = extraer_uso(msgs)
        costo = round(tin * PRECIO_IN + tout * PRECIO_OUT, 6)

        if "__interrupt__" in r and r["__interrupt__"]:
            pausa = r["__interrupt__"][0].value
            return JSONResponse({
                "estado": "pausa_hitl",
                "pausa": pausa.get("action_requests", []),
                "escrituras_previas": 0 if estado_esc["archivo_generado"] is None else 1,
                "metricas": {
                    "llamadas_herramientas": nt,
                    "tokens_entrada": tin,
                    "tokens_salida": tout,
                    "costo_usd": costo,
                    "latencia_s": lat,
                },
            })

        return JSONResponse({
            "estado": "completado",
            "diagnostico": texto_mensaje(msgs[-1]) if msgs else "",
            "archivo_listo": bool(estado_esc["archivo_generado"]),
            "metricas": {
                "llamadas_herramientas": nt,
                "tokens_entrada": tin,
                "tokens_salida": tout,
                "costo_usd": costo,
                "latencia_s": lat,
            },
        })
    except Exception as e:
        return JSONResponse({"error": f"Error al ejecutar el agente: {e}"}, status_code=500)


async def api_decidir(request):
    """Recibe approve o reject desde la UI y reanuda el mismo thread_id con Command(resume=...)."""
    sid = request.path_params["sid"]
    ses = SESIONES.get(sid)
    if not ses or ses["agente"] is None:
        return JSONResponse({"error": "No hay una pausa activa para esta sesión."}, status_code=404)

    body = await request.json()
    dec = str(body.get("decision", "")).lower()
    if dec not in ("approve", "reject"):
        return JSONResponse({"error": "Decisión inválida; usa 'approve' o 'reject'."}, status_code=400)

    try:
        t0 = ses["t_inicio_ia"] or time.perf_counter()
        payload = (
            {"type": "approve"}
            if dec == "approve"
            else {"type": "reject", "message": "La auxiliar rechazó la generación del Excel para revisión manual previa."}
        )
        r = ses["agente"].invoke(Command(resume={"decisions": [payload]}), ses["hilo"])
        lat = round(time.perf_counter() - t0, 2)
        msgs = r.get("messages", [])
        tin, tout, nt = extraer_uso(msgs)
        costo = round(tin * PRECIO_IN + tout * PRECIO_OUT, 6)
        archivo_ok = bool(ses["estado_esc"]["archivo_generado"])

        return JSONResponse({
            "estado": "completado",
            "decision_aplicada": dec,
            "diagnostico": texto_mensaje(msgs[-1]) if msgs else "",
            "archivo_listo": archivo_ok,
            "metricas": {
                "llamadas_herramientas": nt,
                "tokens_entrada": tin,
                "tokens_salida": tout,
                "costo_usd": costo,
                "latencia_s": lat,
            },
        })
    except Exception as e:
        return JSONResponse({"error": f"Error al reanudar el agente: {e}"}, status_code=500)


async def api_descargar(request):
    sid = request.path_params["sid"]
    tipo = request.path_params["tipo"]
    ses = SESIONES.get(sid)
    if not ses:
        return JSONResponse({"error": "Sesión no encontrada."}, status_code=404)

    ruta = ses["salida_excel"] if tipo == "excel" else ses["salida_excel"].with_suffix(".json")
    if not ruta.exists():
        return JSONResponse({"error": "El archivo aún no ha sido aprobado ni generado."}, status_code=404)
    return FileResponse(ruta, filename=ruta.name)


app = Starlette(
    routes=[
        Route("/", index),
        Route("/api/cruzar", api_cruzar, methods=["POST"]),
        Route("/api/investigar/{sid}", api_investigar, methods=["POST"]),
        Route("/api/decidir/{sid}", api_decidir, methods=["POST"]),
        Route("/api/descargar/{sid}/{tipo}", api_descargar, methods=["GET"]),
    ]
)


if __name__ == "__main__":
    print("🚀 ConciliaQR Web UI iniciada en: http://127.0.0.1:8000")
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")
