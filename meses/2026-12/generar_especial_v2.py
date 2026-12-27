"""Especial «El 2026 en viajes», versión 2: foto a pantalla completa, un dato por lámina, créditos al final."""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from veg.render import render_png  # noqa: E402

MES = RAIZ / "meses" / "2026-12"
STOCK = RAIZ / "material" / "stock" / "2026-12"
FUENTES = json.loads((MES / "fuentes-nuevas.json").read_text(encoding="utf-8"))


def f(n):
    return STOCK / f"{n}.jpg"


def creditos_fotos(nombres):
    return "Fotos: " + "; ".join(f"{a} — {FUENTES[n]['autor']} ({FUENTES[n]['licencia']})" for a, n in nombres) + ". Vía Wikimedia Commons."


LAMINAS = {}

# ---------------- 1/4 Argentina (28/12) ----------------
FOTOS_ARG = [("Río", "rio"), ("Copacabana", "copacabana"), ("Puerto Madero", "puertomadero"),
             ("Llao Llao", "llaollao"), ("Isla Saona", "saona"), ("avión", "aerolineas"), ("show", "show")]
LAMINAS["2026-12-28-carrusel-especial-argentina"] = [
    {"foto": f("rio"), "titulo": "El 2026 de los argentinos", "sub": "(especial de fin de año · 1/4)",
     "bajada": "Deslizá y mirá a dónde viajamos", "handle": True, "top": 120},
    {"foto": f("copacabana"), "titulo": "Río de Janeiro", "pos": "center",
     "bajada": "El destino internacional n.º 1.<br>Casi 12 de cada 100 pasajeros."},
    {"foto": f("puertomadero"), "titulo": "Buenos Aires", "pos": "62% center",
     "bajada": "El n.º 1 dentro del país:<br>32% de los pasajeros de cabotaje."},
    {"foto": f("llaollao"), "titulo": "Bariloche", "pos": "30% center",
     "bajada": "El segundo destino nacional<br>más elegido."},
    {"foto": f("saona"), "titulo": "Bayahíbe", "sub": "(República Dominicana)", "pos": "40% center",
     "bajada": "El que más creció: +140%.<br>En la foto, la Isla Saona."},
    {"foto": f("aerolineas"), "titulo": "Aerolíneas Argentinas", "encuadre": True, "tam": 104,
     "bajada": "Llevó 69 de cada 100 pasajeros<br>de cabotaje en noviembre."},
    {"foto": f("show"), "titulo": "Shows que nos movieron", "tam": 110, "pos": "center",
     "bajada": "Bad Bunny: tres River en febrero.<br>Rosalía: cuatro Movistar Arena en agosto."},
    {"titulo": "¿A dónde viajaste en 2026?", "pregunta": "Contanos en los comentarios.<br>Mañana: el mundo y Latinoamérica.",
     "handle": True, "creditos": [
         "<b>Fuentes</b><br>Almundo, balance 2026 de vuelos (destinos y crecimiento frente a 2025). "
         "ANAC, noviembre de 2026, vía Aviación News. Carteleras 2026 (Vía País, Time Out Buenos Aires).",
         "<b>Fotos</b><br>" + creditos_fotos(FOTOS_ARG)[7:] + " La foto del show es del Color Fest 2025 (Italia), "
         "a modo ilustrativo."]},
]

if __name__ == "__main__":
    solo = set(sys.argv[1:])
    for pid, laminas in LAMINAS.items():
        if solo and pid not in solo:
            continue
        carpeta = MES / "piezas" / pid
        for viejo in carpeta.glob("*.png"):
            viejo.unlink()
        for i, d in enumerate(laminas, 1):
            d = {k: (v if not isinstance(v, Path) else v.as_uri()) for k, v in d.items()}
            render_png("lamina_foto", d, carpeta / f"{i:02d}-lamina_foto.png")
        print("render", pid, len(laminas), flush=True)
