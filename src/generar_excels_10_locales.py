"""Genera 10 archivos Excel sintéticos (uno por cada local) y 1 archivo Excel maestro
de la base de datos QR del banco (`base_datos_qr.xlsx`), 100 % anonimizados (Ley 1581)."""
from pathlib import Path
import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

ROOT = Path(__file__).resolve().parents[1]
LOCALES_DIR = ROOT / "datos_ejemplo" / "locales"
BASE_QR_PATH = ROOT / "datos_ejemplo" / "base_datos_qr.xlsx"
LOCALES_DIR.mkdir(parents=True, exist_ok=True)

FECHA = "2026-11-10"

ESCENARIOS = [
    {
        "archivo": "01_local_centro.xlsx",
        "local": "Local 01 Centro",
        "terminal": "QR-01-CTR",
        "comandas": [
            ("CMD-101", "10:15", 50000, ""),
            ("CMD-102", "12:30", 60000, ""),
            ("CMD-103", "15:10", 40000, ""),
        ],
        "banco": [
            ("TX-0101", "10:15", 50000, "acreditada"),
            ("TX-0102", "12:30", 60000, "acreditada"),
            ("TX-0103", "15:10", 40000, "acreditada"),
        ],
    },
    {
        "archivo": "02_local_cable.xlsx",
        "local": "Local 02 Cable",
        "terminal": "QR-02-CBL",
        "comandas": [
            ("CMD-201", "11:00", 90000, ""),
            ("CMD-202", "14:20", 90000, ""),
            ("CMD-203", "17:15", 35000, "todo cuadrado sin novedad"),
        ],
        "banco": [
            ("TX-0201", "11:00", 90000, "acreditada"),
            ("TX-0202", "14:20", 90000, "acreditada"),
        ],
    },
    {
        "archivo": "03_local_norte.xlsx",
        "local": "Local 03 Norte",
        "terminal": "QR-03-NRT",
        "comandas": [
            ("CMD-301", "11:20", 100000, ""),
            ("CMD-302", "12:15", 80000, "Se olvidó digitar comanda mesa 4 por $40 000 cobrada por QR"),
        ],
        "banco": [
            ("TX-0301", "11:20", 100000, "acreditada"),
            ("TX-0302", "12:15", 80000, "acreditada"),
            ("TX-0303", "12:18", 40000, "acreditada"),
        ],
    },
    {
        "archivo": "04_local_palermo.xlsx",
        "local": "Local 04 Palermo",
        "terminal": "QR-04-PLM",
        "comandas": [
            ("CMD-401", "13:05", 160000, ""),
            ("CMD-402", "15:10", 100000, "Cliente pagó dos veces el mismo QR de $50 000 por error"),
        ],
        "banco": [
            ("TX-0401", "13:05", 160000, "acreditada"),
            ("TX-0402", "15:10", 100000, "acreditada"),
            ("TX-0403", "15:11", 50000, "acreditada"),
        ],
    },
    {
        "archivo": "05_local_chipre.xlsx",
        "local": "Local 05 Chipre",
        "terminal": "QR-05-CHP",
        "comandas": [
            ("CMD-501", "11:45", 90000, ""),
            ("CMD-502", "13:15", 60000, "A las 13:15 falló nuestro QR y cobramos $60 000 con el QR de Local 06 Milán"),
        ],
        "banco": [
            ("TX-0501", "11:45", 90000, "acreditada"),
        ],
    },
    {
        "archivo": "06_local_milan.xlsx",
        "local": "Local 06 Milán",
        "terminal": "QR-06-MLN",
        "comandas": [
            ("CMD-601", "12:00", 120000, ""),
            ("CMD-602", "13:15", 50000, "Se prestó QR-06-MLN a Local 05 Chipre por $60 000 a las 13:15"),
        ],
        "banco": [
            ("TX-0601", "12:00", 120000, "acreditada"),
            ("TX-0602", "13:15", 50000, "acreditada"),
            ("TX-0603", "13:15", 60000, "acreditada"),
        ],
    },
    {
        "archivo": "07_local_estrella.xlsx",
        "local": "Local 07 Estrella",
        "terminal": "QR-07-EST",
        "comandas": [
            ("CMD-701", "12:40", 135000, "Cliente dividió pago en dos QR ($85 000 + $50 000)"),
        ],
        "banco": [
            ("TX-0701", "12:40", 85000, "acreditada"),
            ("TX-0702", "12:41", 50000, "acreditada"),
        ],
    },
    {
        "archivo": "08_local_palogrande.xlsx",
        "local": "Local 08 Palogrande",
        "terminal": "QR-08-PLG",
        "comandas": [
            ("CMD-801", "14:00", 100000, ""),
            ("CMD-802", "16:05", 21000, "Error de digitación: se digitó $21 000 en vez de $12 000"),
        ],
        "banco": [
            ("TX-0801", "14:00", 100000, "acreditada"),
            ("TX-0802", "16:05", 12000, "acreditada"),
        ],
    },
    {
        "archivo": "09_local_versalles.xlsx",
        "local": "Local 09 Versalles",
        "terminal": "QR-09-VRS",
        "comandas": [
            ("CMD-901", "11:50", 95000, ""),
            ("CMD-902", "14:20", 25000, ""),
        ],
        "banco": [
            ("TX-0901", "11:50", 95000, "acreditada"),
        ],
    },
    {
        "archivo": "10_local_san_jorge.xlsx",
        "local": "Local 10 San Jorge",
        "terminal": "QR-10-SJR",
        "comandas": [
            ("CMD-1001", "10:05", 75000, ""),
        ],
        "banco": [
            ("TX-1001", "10:05", 75000, "acreditada"),
            ("TX-1002", "16:40", 45000, "acreditada"),
        ],
    },
]

HDR_FILL = PatternFill("solid", fgColor="1E3A5F")
HDR_FONT = Font(bold=True, color="FFFFFF", name="Calibri", size=11)


def estilizar_hoja(ws):
    for cell in ws[1]:
        cell.fill = HDR_FILL
        cell.font = HDR_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")
    for col in ws.columns:
        ancho = max(len(str(c.value or "")) for c in col) + 4
        ws.column_dimensions[col[0].column_letter].width = min(ancho, 52)


def generar_todos():
    wb_qr = openpyxl.Workbook()
    ws_qr = wb_qr.active
    ws_qr.title = "Base_Datos_QR"
    ws_qr.append(["fecha", "local", "terminal_qr", "id_tx_qr", "hora", "monto_banco_cop", "estado_banco"])

    for esc in ESCENARIOS:
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "Comandas_QR"
        ws.append(["fecha", "local", "terminal_qr", "id_comanda", "hora", "monto_comanda_cop", "nota_caja"])
        for cid, hora, monto, nota in esc["comandas"]:
            ws.append([FECHA, esc["local"], esc["terminal"], cid, hora, monto, nota])
        estilizar_hoja(ws)
        wb.save(LOCALES_DIR / esc["archivo"])

        for tid, hora, monto, est in esc["banco"]:
            ws_qr.append([FECHA, esc["local"], esc["terminal"], tid, hora, monto, est])

    estilizar_hoja(ws_qr)
    wb_qr.save(BASE_QR_PATH)
    print(f"✅ Generados {len(ESCENARIOS)} archivos Excel de locales en: {LOCALES_DIR}")
    print(f"✅ Generada base de datos maestra QR en: {BASE_QR_PATH}")


if __name__ == "__main__":
    generar_todos()
