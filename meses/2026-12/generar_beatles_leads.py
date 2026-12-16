"""Historias de captación para The Beatle Experience (pedido de Manuel, 16/12/2026).

Precio tomado del PDF docs/beatles/The_Beatle_Experience_-_De_Londres_a_Liverpool_-_Viajar_en_Grupo.pdf
(subido al repo el 07/12/2026): USD 7.100 final en doble, seña USD 1.000, saldo en 6 cuotas, tarifa anticipada
reservando durante 2026. Si cambia, hay que rehacer la placa 3.

Uso: .venv/bin/python meses/2026-12/generar_beatles_leads.py
"""
import json
import sys
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from veg.render import render_png  # noqa: E402

MES = RAIZ / "meses" / "2026-12"
STOCK = RAIZ / "material" / "stock" / "2026-12"
FUENTES = json.loads((MES / "fuentes-nuevas.json").read_text(encoding="utf-8"))
SALIDA = MES / "piezas" / "2026-12-17-historias-beatles"


def cred(nombre):
    c = FUENTES[nombre]
    return f"Foto: {c['autor'].strip()} ({c['licencia']}), vía Wikimedia Commons"


PLACAS = [
    {"etiqueta": "The Beatle Experience 2027", "titulo": "Liverpool te espera",
     "texto": "La Beatleweek 2027 con Alejandra Peñalva y Myrna Cappiello.",
     "foto": STOCK / "mathew-noche.jpg", "posicion": "abajo", "credito": cred("mathew-noche")},
    {"etiqueta": "25/08 al 04/09/2027", "titulo": "Londres y Liverpool",
     "texto": "11 días · Hoteles 4* · Cóctel con Freda Kelly · Tour Beatle · Música en vivo en The Cavern.",
     "foto": STOCK / "estatua.jpg", "posicion": "abajo", "tam": 90, "credito": cred("estatua")},
    {"etiqueta": "Tarifa anticipada", "titulo": "USD 7.100 final",
     "texto": "Por persona en habitación doble. Seña USD 1.000 y el saldo en 6 cuotas fijas sin interés.",
     "cta": "Solo reservando en 2026.", "alineacion": "centro", "top": 560},
    {"etiqueta": "¿Querés el itinerario?", "titulo": "Escribinos BEATLES",
     "texto": "Mandanos la palabra BEATLES por mensaje directo y Bettina te envía el PDF completo.",
     "foto": STOCK / "cavern-luces.jpg", "posicion": "abajo", "tam": 92, "credito": cred("cavern-luces")},
]

SALIDA.mkdir(parents=True, exist_ok=True)
for i, datos in enumerate(PLACAS, 1):
    if datos.get("foto") and not datos["foto"].exists():
        raise SystemExit(f"Falta la foto {datos['foto']}")
    png = SALIDA / f"{i:02d}.png"
    render_png("historia", datos, png)
    Image.open(png).convert("RGB").save(SALIDA / f"{i:02d}.jpg", "JPEG", quality=92)
    print("render", png.name, flush=True)
