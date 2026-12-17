"""Conteo de temas del feedback del convertidor de planillas, Nivel 1.

Corpus: notas/ensayo/datos/feedback-real.csv
Etiquetas: puestas a mano entrada por entrada (TAGS abajo); el script solo cuenta.
Uso: python3 2026-12-16-2224-feedback.py [ruta_csv]
"""
import csv, sys
from collections import Counter, defaultdict

CSV = sys.argv[1] if len(sys.argv) > 1 else "notas/ensayo/datos/feedback-real.csv"
AUD = {"u_2e6ff5", "u_811e9d", "u_a1dd4b", "u_44ef6d", "u_133e76"}
INTERNAL = {"u_1e59b4", "u_579e4b"}
RELEASE = "2026-12-10T16:00:00Z"  # avisos renombrados en los datos de uso

THEMES = {
    "volumen": "La tanda de la mañana satura el WhatsApp",
    "marcar": "Marcar una por una es una carga",
    "avisos": "Los avisos no dicen qué falta ni de qué alumno",
    "ritmo": "Revisan en otro momento que el de la tanda",
    "dato": "Dato equivocado sin aviso",
    "alumno": "Cuándo le llega al alumno",
    "praise": "Elogios",
    "weak": "Señal débil",
    "out": "Fuera de alcance",
}
# id: (parte, tipo, tema, secundaria)
TAGS = {
    1: ("", "", "out", "acceso: cambiar de número"), 2: ("", "", "out", "acceso: alta"),
    3: ("", "", "out", "alumna: Nivel 2"), 4: ("tanda", "complaint", "volumen", ""),
    5: ("lectura", "praise", "praise", ""), 6: ("tanda", "complaint", "volumen", ""),
    7: ("avisos", "usability", "avisos", ""), 8: ("", "", "out", "prospecto: running"),
    9: ("lectura", "bug", "dato", "interno"), 10: ("marcado", "usability", "marcar", ""),
    11: ("lectura", "praise", "praise", ""), 12: ("marcado", "usability", "marcar", ""),
    13: ("tanda", "complaint", "volumen", ""), 14: ("avisos", "usability", "avisos", ""),
    15: ("tanda", "complaint", "volumen", ""), 16: ("", "", "out", "precio"),
    17: ("tanda", "complaint", "volumen", "avisos"), 18: ("avisos", "bug", "avisos", "solo avisos, ninguna imagen"),
    19: ("tanda", "usability", "volumen", ""), 20: ("lectura", "praise", "praise", ""),
    21: ("imagen", "praise", "praise", "request: logo"), 22: ("tanda", "complaint", "volumen", ""),
    23: ("marcado", "usability", "marcar", ""), 24: ("tanda", "request", "ritmo", "hora de envío"),
    25: ("tanda", "bug", "weak", "imágenes no entregadas por falta de conexión"),
    26: ("marcado", "request", "marcar", "ritmo"), 27: ("imagen", "usability", "weak", "letra chica en celular viejo"),
    28: ("", "", "out", "plan para gimnasios y facturación (comprador)"), 29: ("tanda", "complaint", "volumen", "avisos"),
    30: ("lectura", "praise", "praise", ""), 31: ("tanda", "complaint", "volumen", "interno"),
    32: ("marcado", "usability", "ritmo", ""), 33: ("tanda", "complaint", "volumen", "request: panel web (comprador)"),
    34: ("lectura", "bug", "dato", ""), 35: ("marcado", "complaint", "marcar", ""),
    36: ("tanda", "complaint", "volumen", ""), 37: ("lectura", "praise", "praise", ""),
    38: ("avisos", "bug", "avisos", ""), 39: ("marcado", "bug", "weak", "el botón dice 'ya registramos' sin haber marcado"),
    40: ("avisos", "usability", "avisos", ""), 41: ("tanda", "request", "volumen", "marcado"),
    42: ("", "", "out", "alumna: Nivel 2"), 43: ("avisos", "usability", "avisos", ""),
    44: ("marcado", "request", "marcar", ""), 45: ("tanda", "complaint", "volumen", ""),
    46: ("imagen", "praise", "praise", "request: QR al video"), 47: ("lectura", "bug", "dato", "interno"),
    48: ("imagen", "request", "weak", "también en PDF para imprimir"), 49: ("tanda", "complaint", "volumen", ""),
    50: ("avisos", "bug", "avisos", ""), 51: ("", "", "out", "prospecta: busca herramienta"),
    52: ("lectura", "bug", "dato", ""), 53: ("tanda", "complaint", "volumen", ""),
    54: ("marcado", "usability", "marcar", ""), 55: ("imagen", "praise", "praise", ""),
    56: ("marcado", "complaint", "marcar", "ritmo"), 57: ("", "", "out", "baja de la prueba"),
    58: ("imagen", "praise", "praise", "request: que el alumno marque"), 59: ("avisos", "bug", "avisos", ""),
    60: ("tanda", "request", "ritmo", "pausar los sábados"), 61: ("marcado", "complaint", "marcar", ""),
    62: ("marcado", "usability", "ritmo", ""), 63: ("lectura", "bug", "weak", "doble turno: llega una sola rutina"),
    64: ("tanda", "complaint", "volumen", ""), 65: ("tanda", "request", "volumen", "buscar por alumno"),
    66: ("avisos", "complaint", "avisos", ""), 67: ("marcado", "complaint", "marcar", "praise"),
    68: ("", "praise", "praise", ""), 69: ("tanda", "request", "ritmo", "hora de envío"),
    70: ("", "", "out", "prospecto: quiere sumarse"), 71: ("", "", "out", "prospecto: quiere sumarse"),
    72: ("", "", "out", "privacidad de datos de alumnos"), 73: ("avisos", "complaint", "avisos", ""),
    74: ("tanda", "complaint", "volumen", ""), 75: ("tanda", "usability", "ritmo", ""),
    76: ("marcado", "complaint", "marcar", ""), 77: ("avisos", "bug", "avisos", ""),
    78: ("tanda", "complaint", "volumen", ""), 79: ("avisos", "bug", "avisos", "solo avisos, ninguna imagen"),
    80: ("tanda", "usability", "volumen", ""), 81: ("avisos", "complaint", "avisos", ""),
    82: ("marcado", "request", "marcar", ""), 83: ("envio-alumno", "request", "alumno", ""),
    84: ("lectura", "praise", "praise", ""), 85: ("", "", "out", "reseña sin contenido"),
    86: ("imagen", "praise", "praise", "request: más alumnos"), 87: ("marcado", "request", "marcar", ""),
    88: ("envio-alumno", "request", "alumno", "praise"), 89: ("tanda", "complaint", "volumen", ""),
    90: ("tanda", "praise", "praise", "ritmo"), 91: ("", "", "out", "pago desde Uruguay"),
    92: ("tanda", "request", "volumen", ""), 93: ("avisos", "usability", "avisos", ""),
    94: ("imagen", "praise", "praise", "request: ver la semana"), 95: ("marcado", "usability", "marcar", ""),
    96: ("envio-alumno", "request", "alumno", ""), 97: ("tanda", "complaint", "volumen", "praise"),
    98: ("tanda", "request", "ritmo", "hora de envío"), 99: ("lectura", "praise", "praise", ""),
    100: ("avisos", "bug", "avisos", ""), 101: ("", "praise", "praise", "precio en pesos uruguayos"),
    102: ("marcado", "complaint", "marcar", ""), 103: ("envio-alumno", "request", "alumno", ""),
    104: ("marcado", "usability", "ritmo", ""), 105: ("tanda", "complaint", "volumen", ""),
    106: ("lectura", "praise", "praise", ""), 107: ("", "", "out", "prospecto en Brasil"),
    108: ("marcado", "complaint", "marcar", ""), 109: ("marcado", "usability", "ritmo", ""),
    110: ("marcado", "usability", "ritmo", ""), 111: ("envio-alumno", "request", "alumno", ""),
    112: ("avisos", "bug", "avisos", ""), 113: ("tanda", "request", "volumen", "almacenamiento"),
    114: ("", "praise", "praise", "envio-alumno"), 115: ("marcado", "request", "marcar", ""),
    116: ("", "", "out", "cobro de cuotas"), 117: ("tanda", "complaint", "volumen", ""),
    118: ("marcado", "usability", "weak", "dejó de marcar por un viaje; el volumen no le molestó"),
    119: ("envio-alumno", "request", "alumno", ""), 120: ("", "praise", "praise", "envio-alumno"),
}

rows = list(csv.DictReader(open(CSV, encoding="utf-8")))
assert len(rows) == len(TAGS) == 120
for r in rows:
    n = int(r["id"][3:])
    r["parte"], r["tipo"], r["tema"], r["sec"] = TAGS[n]
    u = r["user_id"]
    r["seg"] = "audiencia" if u in AUD else "interno" if u in INTERNAL else "expuesto fuera" if u else "sin identificar"

inscope = [r for r in rows if r["tema"] != "out"]
print(f"total {len(rows)} · fuera de alcance {len(rows) - len(inscope)} · en alcance {len(inscope)}")
print(f"en alcance de la audiencia: {sum(r['seg']=='audiencia' for r in inscope)}")

for key in ["volumen", "marcar", "avisos", "ritmo", "dato", "alumno", "praise"]:
    g = [r for r in inscope if r["tema"] == key]
    pre = sum(r["fecha"] < RELEASE for r in g)
    days = Counter(r["fecha"][:10] for r in g)
    print(f"\n## {THEMES[key]}: {len(g)} ({len(g)/len(inscope):.0%} de en alcance)")
    print("  fuentes:", dict(Counter(r["fuente"] for r in g)))
    print("  segmentos:", dict(Counter(r["seg"] for r in g)))
    print("  personas identificadas:", len({r["user_id"] for r in g if r["user_id"]}),
          dict(Counter(r["user_id"] for r in g if r["user_id"])))
    print("  tipos:", dict(Counter(r["tipo"] for r in g)))
    print(f"  antes del {RELEASE[:10]} 16h UTC: {pre} · después: {len(g) - pre}")
    print("  por día:", dict(sorted(days.items())))
    print("  ids:", " ".join(r["id"] for r in g))

print("\n## Señales débiles")
for r in inscope:
    if r["tema"] == "weak":
        print(f"  {r['id']} {r['fuente']} {r['seg']}: {r['sec']}")
print("\n## Fuera de alcance")
print("  ", dict(Counter(r["sec"].split(":")[0] for r in rows if r["tema"] == "out")))

print("\n## Por persona de la audiencia")
for u in sorted(AUD):
    g = [r for r in rows if r["user_id"] == u]
    print(f"  {u}: {len(g)} ->", dict(Counter(r["tema"] for r in g)))

print("\n## Solicitudes dentro de elogios")
for r in inscope:
    if r["tema"] == "praise" and r["sec"]:
        print(f"  {r['id']}: {r['sec']}")
