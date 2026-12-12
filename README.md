# ConciliaQR — Entregable Final Independiente (Grupo 8 · UNAL)

Carpeta autónoma fuera del repositorio del curso con la **presentación tipo Shark Tank** y el **agente final** capaz de cruzar **10 archivos Excel de locales** contra el **Excel maestro de la base de datos QR**.

## Contenido
- `presentacion/presentacion_shark_tank.html` — Presentación interactiva (botón Claro/Oscuro `T`, Notas `N`, Q&A `Q`, Pantalla completa `F`).
- `presentacion/presentacion_shark_tank.md` — Guion de 6 minutos (Luisa, Johan y Juan Sebastián) y respuestas para los Tiburones.
- `aplicativo/conciliaqr_app.html` — **Aplicativo de demostración** que funciona solo en el navegador, sin instalar nada ni clave de API (ver abajo).
- `datos_ejemplo/locales/` — **10 archivos Excel sintéticos** (`01_local_centro.xlsx` a `10_local_san_jorge.xlsx`), 100 % anonimizados (Ley 1581).
- `datos_ejemplo/base_datos_qr.xlsx` — **Base de datos maestra QR** del banco para los 10 locales.
- `datos_ejemplo/documentos_operativos/` — Catálogo de los 10 terminales QR y circulares 2025/2026 (BM25 `k=3`).
- `src/agente_concilia_qr.py` — Agente híbrido completo (Python determinista + LangGraph + Gemini Flash-Lite + BM25 + Guardrails + Aprobación Humana).
- `salidas/` — Carpeta donde se genera `reporte_conciliado_qr.xlsx` (resaltado en verde/amarillo/rojo/azul) solo tras aprobación humana.

## Aplicativo de demostración (sin instalar nada)
Abre `aplicativo/conciliaqr_app.html` con doble clic en Chrome o Edge. Funciona sin internet y sin clave de Gemini.

1. **Datos del día:** usa el caso del pitch (los mismos 10 locales de `datos_ejemplo/`) o genera un día sintético con semilla, número de locales y tipos de novedad.
2. **Cruce en Python:** compara banco y comandas transacción por transacción; detecta cobros sin comanda, pagos duplicados, comandas sin pago, montos mal digitados, pagos divididos y cruces entre locales.
3. **El agente investiga:** lee las notas de caja (detecta notas engañosas y maliciosas) y busca con BM25 en los documentos operativos. Es una simulación con reglas; en producción este paso lo hace `src/agente_concilia_qr.py` con Gemini.
4. **Aprobación humana:** la auxiliar aprueba, edita o rechaza cada alerta.
5. **Reporte:** descarga el Excel conciliado con colores (verde, amarillo, rojo, azul) y el registro de auditoría.

Atajos: agrega `#demo` al final de la dirección para recorrer todo el flujo de una vez, o `#demo-aprobacion` para detenerse en la aprobación.
El botón «Descargar los Excel de entrada (.zip)» genera archivos con el mismo formato que lee `src/agente_concilia_qr.py`.

## Cómo ejecutar el agente (usando el entorno del curso)
```powershell
cd "c:\Users\LUISA\Documents\Universidad\Nacho\Agentes de IA\ConciliaQR-Entregable-Final"

# 1. Modo interactivo (pausa real en consola para Aprobar/Rechazar el Excel final)
..\Curso-Agentes-AI-Estudiantes\.venv\Scripts\python.exe src\agente_concilia_qr.py

# 2. Modo solo lectura (0 escrituras, solo diagnóstico en pantalla)
..\Curso-Agentes-AI-Estudiantes\.venv\Scripts\python.exe src\agente_concilia_qr.py --solo-lectura

# 3. Usar tus propios 10 Excel y tu propia base QR (anonimizados)
..\Curso-Agentes-AI-Estudiantes\.venv\Scripts\python.exe src\agente_concilia_qr.py --carpeta-locales "ruta\a\mis_10_locales" --excel-qr "ruta\a\mi_base_qr.xlsx"
```

## Interfaz web local (subir los 10 Excel + Excel del banco y descargar informe)
- Doble clic en `INICIAR_APP.bat` o ejecuta:
```powershell
..\Curso-Agentes-AI-Estudiantes\.venv\Scripts\python.exe src\app_web.py
```
- Abre `http://127.0.0.1:8000` en tu navegador.
