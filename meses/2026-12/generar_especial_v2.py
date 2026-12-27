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

def cierre(titulo, pregunta, fuentes, fotos, extra=""):
    return {"titulo": titulo, "pregunta": pregunta, "handle": True, "creditos": [
        "<b>Fuentes</b><br>" + fuentes, "<b>Fotos</b><br>" + creditos_fotos(fotos)[7:] + extra]}


# ---------------- 2/4 Mundo (29/12) ----------------
LAMINAS["2026-12-29-carrusel-especial-mundo"] = [
    {"foto": f("watarun"), "titulo": "El 2026 en el mundo", "sub": "(especial de fin de año · 2/4)",
     "bajada": "Deslizá y mirá qué eligieron los viajeros", "handle": True, "pos": "35% center"},
    {"foto": f("bangkok_noche"), "titulo": "Bangkok", "encuadre": True,
     "bajada": "La ciudad más visitada del mundo:<br>30,3 millones de turistas en 2025."},
    {"foto": f("avion_aa"), "titulo": "American Airlines", "tam": 108, "pos": "60% center",
     "bajada": "N.º 1: 198.917 vuelos en diciembre.<br>LATAM, 9.ª: única latina del top 10."},
    {"foto": f("gramado"), "titulo": "Gramado, Brasil", "pos": "45% center",
     "bajada": "El mejor hotel de Latinoamérica<br>está acá: Colline de France."},
    {"foto": f("porto"), "titulo": "Porto", "pos": "70% center",
     "bajada": "La experiencia más valorada<br>del mundo: The Unvanquished Tour."},
    {"foto": f("tulum"), "titulo": "Tulum", "pos": "40% center",
     "bajada": "El que más creció en búsquedas<br>entre los viajeros mexicanos."},
    cierre("¿Cuál te sorprendió?", "Contanos en los comentarios.<br>Mañana: deportes y nieve.",
           "Euromonitor, último ranking publicado (llegadas de 2025). OAG, vuelos programados en diciembre de 2026. "
           "Tripadvisor Travelers' Choice 2026. Despegar, datos de cada país en 2026.",
           [("Wat Arun", "watarun"), ("Bangkok", "bangkok_noche"), ("avión", "avion_aa"), ("Gramado", "gramado"),
            ("Porto", "porto"), ("Tulum", "tulum")]),
]

# ---------------- 3/4 Deportes y nieve (30/12) ----------------
LAMINAS["2026-12-30-carrusel-especial-deportes"] = [
    {"foto": f("azteca"), "titulo": "Viajar para alentar", "sub": "(especial de fin de año · 3/4)",
     "bajada": "El 2026 en las tribunas", "handle": True, "pos": "88% center"},
    {"foto": f("metlife"), "titulo": "Mundial 2026", "pos": "40% center",
     "bajada": "Récord: 6.810.966 espectadores.<br>La final, acá: 80.663 personas."},
    {"foto": f("haas"), "titulo": "Fórmula 1", "pos": "42% center",
     "bajada": "Récord: 7,2 millones de espectadores.<br>Silverstone, el GP con más público."},
    {"foto": f("cortina"), "titulo": "Milano Cortina 2026", "tam": 104, "pos": "30% center",
     "bajada": "1,3 millones de entradas.<br>El 63% del público llegó del exterior."},
    {"foto": f("valthorens"), "titulo": "Val Thorens", "pos": "65% center",
     "bajada": "Mejor centro de ski del mundo,<br>por 11.ª vez."},
    {"foto": f("catedral"), "titulo": "Cerro Catedral", "pos": "40% center",
     "bajada": "El centro de ski más convocante<br>de la Argentina en 2026."},
    cierre("¿Para qué viajarías?", "¿Un partido, una carrera o la nieve?<br>Mañana: los destinos lejanos.",
           "FIFA. Fórmula 1, balance de la temporada 2026. olympics.com. World Ski Awards 2026. "
           "Prensa argentina sobre la temporada de invierno 2026.",
           [("Estadio Azteca", "azteca"), ("MetLife Stadium", "metlife"), ("Silverstone", "haas"),
            ("Cortina", "cortina"), ("Val Thorens", "valthorens"), ("Cerro Catedral", "catedral")],
           " La foto de Marruecos es de Chefchaouen." if False else ""),
]

# ---------------- 4/4 Exóticos (31/12) ----------------
LAMINAS["2026-12-31-carrusel-especial-exoticos"] = [
    {"foto": f("kioto"), "titulo": "Cada vez más lejos", "sub": "(especial de fin de año · 4/4)",
     "bajada": "Los destinos exóticos que más crecen", "handle": True, "pos": "50% center"},
    {"foto": f("tokio"), "titulo": "Japón", "pos": "55% center",
     "bajada": "De 1,2% a 2,2% de las reservas<br>de argentinos en un año."},
    {"foto": f("seul"), "titulo": "Seúl", "pos": "50% center",
     "bajada": "+84% de reservas.<br>Johannesburgo +175%, El Cairo +98%."},
    {"foto": f("chefchaouen"), "titulo": "Marruecos", "pos": "50% center",
     "bajada": "Con Egipto y Sudáfrica,<br>en el radar 2027."},
    cierre("¿A dónde te animás en 2027?", "Contanos tu destino soñado.<br>¡Feliz año nuevo! 🥂",
           "GuruWalk, reservas de argentinos. Despegar, primer semestre de 2025 frente a 2024 (último dato "
           "publicado). Tip Travel, tendencias 2026-2027.",
           [("Kioto", "kioto"), ("Tokio", "tokio"), ("Seúl", "seul"), ("Chefchaouen (Marruecos)", "chefchaouen")]),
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
