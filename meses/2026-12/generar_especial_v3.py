"""Especial «El 2026 en viajes», versión 3 (28/12): 8 secciones, un carrusel por día del 28/12 al 04/01.

Pedido de Manuel: cada sección es un ranking propio. Foto a pantalla completa, un ganador por lámina,
fuentes y créditos en la última. Datos: los mismos verificados el 27/12 (ver generar_especial_2026.py).
Uso: .venv/bin/python meses/2026-12/generar_especial_v3.py [ids...]
"""
import json
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from veg.render import render_png  # noqa: E402

MES = RAIZ / "meses" / "2026-12"
STOCK = RAIZ / "material" / "stock" / "2026-12"
FUENTES = json.loads((MES / "fuentes-nuevas.json").read_text(encoding="utf-8"))
HT = ["#viajarengrupo", "#viajesgrupales", "#agenciadeviajes", "#resumen2026"]
CONTACTO = "📲 El WhatsApp de Bettina está en el link de nuestro perfil."
PIE = "Fotos con licencia libre; créditos y fuentes en la última lámina."
PIE_VIDEO = "Videos de Pexels; fuentes en la última lámina."
# Láminas de video hechas con una foto con licencia (paneo), cuando no hay video de Pexels del lugar.
FOTO_EN_VIDEO = {"2026-12-31-especial-4-aerolineas":
                 "<br>Aerolíneas Argentinas: foto de Carlos Delgado (CC BY-SA 3.0), vía Wikimedia Commons.",
                 "2027-01-01-especial-5-hoteles":
                 "<br>Bandung: foto de Afrogindahood (CC BY-SA 4.0), vía Wikimedia Commons."}
# Secciones que ya tienen los videos de Pexels de Manuel montados (meses/2026-12/videos_especial_v3.py).
CON_VIDEO = {"2026-12-28-especial-1-argentinos", "2026-12-29-especial-2-mundo", "2026-12-30-especial-3-ski",
             "2026-12-31-especial-4-aerolineas", "2027-01-01-especial-5-hoteles", "2027-01-02-especial-6-experiencias",
             "2027-01-03-especial-7-entretenimiento"}


def f(n):
    return STOCK / f"{n}.jpg"


def portada(foto, titulo, n, bajada="Deslizá y mirá el ranking", **kw):
    return {"foto": f(foto), "titulo": titulo, "sub": f"(especial 2026 · {n}/8)", "bajada": bajada,
            "handle": True, "_foto": foto, **kw}


def lam(foto, titulo, bajada, **kw):
    return {"foto": f(foto), "titulo": titulo, "bajada": bajada, "_foto": foto, **kw}


def top(foto, puesto, chip, titulo, lugar="", dato="", dato_txt="", **kw):
    """Lámina de ranking visual (plantilla lamina_top): puesto grande, nombre y un dato. Pedido de Manuel 28/12."""
    return {"foto": f(foto), "puesto": puesto, "chip": chip, "titulo": titulo, "lugar": lugar, "dato": dato,
            "dato_txt": dato_txt, "_foto": foto, "_plantilla": "lamina_top", **kw}


def plantilla(d):
    return d.get("_plantilla", "lamina_foto")


def cierre(titulo, pregunta, fuentes, extra=""):
    return {"titulo": titulo, "pregunta": pregunta, "handle": True, "_fuentes": fuentes, "_extra": extra}


SECCIONES = {}


def seccion(pid, tablero, fecha, hora, titulo, laminas, texto, tags):
    SECCIONES[pid] = {"tablero": tablero, "fecha": fecha, "hora": hora, "titulo": titulo,
                      "laminas": laminas, "texto": texto, "hashtags": HT + tags}


seccion("2026-12-28-especial-1-argentinos", "dic", "2026-12-28", "20:00", "Los destinos más elegidos por los argentinos", [
    portada("rio", "Los destinos que más eligieron los argentinos", 1, tam=104),
    lam("copacabana", "Río de Janeiro", "N.º 1 en el exterior.<br>Casi 12 de cada 100 pasajeros."),
    lam("madrid", "Madrid", "N.º 2 en el exterior:<br>9 de cada 100 pasajeros."),
    lam("puntacana", "Punta Cana", "N.º 3 en el exterior."),
    lam("miami", "Miami", "N.º 4 en el exterior."),
    lam("floripa", "Florianópolis", "N.º 5 en el exterior."),
    lam("puertomadero", "Buenos Aires", "N.º 1 dentro del país:<br>32% de los pasajeros de cabotaje.", pos="62% center"),
    lam("llaollao", "Bariloche", "N.º 2 dentro del país.<br>Le siguen Iguazú, Córdoba y Mendoza.", pos="30% center"),
    lam("saona", "Bayahíbe", "El que más creció en reservas:<br>+140%.", sub="(República Dominicana)", pos="100% center"),
    cierre("¿A dónde viajaste en 2026?", "Contanos en los comentarios.<br>Mañana: las ciudades más visitadas del mundo.",
           "Almundo, balance 2026 de vuelos (ventas de 2026 frente a 2025)."),
], "Así viajamos los argentinos en 2026 ✈️\n\n"
   "Arrancamos nuestro especial de fin de año: ocho rankings, uno por día, con lo que más eligieron los viajeros. "
   "Hoy, los destinos favoritos de los argentinos, afuera y adentro del país, y el que más creció. Deslizá 👉\n\n"
   "¿Y vos? Dejanos tu comentario: ¿a dónde viajaste este año?", ["#argentinos", "#destinos"])

seccion("2026-12-29-especial-2-mundo", "dic", "2026-12-29", "13:00", "Las ciudades más visitadas del mundo", [
    portada("watarun", "Las ciudades más visitadas del mundo", 2, pos="35% center"),
    top("bangkok_noche", 1, "Del mundo", "Bangkok", "Tailandia", "30,3 M", "de turistas<br>en un año", encuadre=True),
    top("hongkong", 2, "Del mundo", "Hong Kong", "China"),
    top("londres", 3, "Del mundo", "Londres", "Reino Unido"),
    top("macao", 4, "Del mundo", "Macao", "China"),
    top("estambul", 5, "Del mundo", "Estambul", "Turquía"),
    cierre("¿Cuál conocés?", "Contanos en los comentarios.<br>Mañana: los centros de ski más elegidos.",
           "Euromonitor, último ranking publicado (llegadas internacionales de 2025)."),
], "Las ciudades que más turistas recibieron 🌍\n\n"
   "Segunda parte de nuestro especial: el ranking de las ciudades más visitadas del mundo. Asia se lleva el podio. "
   "Deslizá 👉\n\n¿Cuál ya conocés y cuál tenés pendiente? Dejanos tu comentario.", ["#bangkok", "#viajaralmundo"])

seccion("2026-12-30-especial-3-ski", "dic", "2026-12-30", "13:00", "Los centros de ski más elegidos", [
    portada("valthorens", "Los centros de ski y snowboard del año", 3, tam=104, pos="30% center"),
    top("valthorens", 1, "Del mundo", "Val Thorens", "Francia", "11 veces", "elegido el mejor<br>centro de ski", pos="65% center"),
    top("laax", 1, "Freestyle y snowboard", "LAAX", "Suiza", dato_txt=""),
    top("catedral", 1, "En la Argentina", "Cerro Catedral", "Bariloche", dato="", pos="40% center"),
    top("castor", "", "Temporada 2026", "Cerro Castor", "Ushuaia", "+24%", "de visitantes<br>en el arranque"),
    top("lenas", "", "Temporada 2026", "Las Leñas", "Mendoza", "2.000", "visitantes por día<br>el finde del 9 de julio"),
    cierre("¿Ski o snowboard?", "Contanos en los comentarios.<br>Mañana: las aerolíneas que más volaron.",
           "World Ski Awards 2026. Prensa argentina sobre la temporada de invierno 2026."),
], "Los centros de ski y snowboard que marcaron el año ⛷️🏂\n\n"
   "Tercera parte de nuestro especial: los mejores del mundo según los World Ski Awards y los que más gente "
   "movieron en la Argentina. Deslizá 👉\n\n¿Sos de ski o de snowboard? Dejanos tu comentario.", ["#ski", "#snowboard"])

seccion("2026-12-31-especial-4-aerolineas", "dic", "2026-12-31", "11:00", "Las aerolíneas que más volaron", [
    portada("aerolineas", "Las aerolíneas que más volaron", 4, encuadre=True, tam=110),
    top("avion_aa", 1, "Del mundo", "American Airlines", "Estados Unidos", "198.917", "vuelos<br>en diciembre", tam=104, pos="60% center"),
    top("united", 2, "Del mundo", "United Airlines", "Estados Unidos", "156.014", "vuelos<br>en diciembre", tam=104, encuadre=True),
    top("latam", 9, "Del mundo", "LATAM", "Latinoamérica", "Top 10", "la única aerolínea<br>latinoamericana", encuadre=True),
    top("aerolineas", 1, "En el país", "Aerolíneas Argentinas", "", "69%", "de los pasajeros de<br>cabotaje en noviembre", encuadre=True, tam=100),
    top("jetsmart", 2, "En el país", "JetSMART", "", "29%", "de los pasajeros de<br>cabotaje en noviembre", encuadre=True),
    cierre("¿Con cuál volaste este año?", "Contanos en los comentarios.<br>¡Feliz año nuevo! 🥂",
           "OAG, vuelos programados en diciembre de 2026. ANAC, noviembre de 2026 (vía Aviación News)."),
], "Las aerolíneas que más volaron ✈️\n\n"
   "Cuarta parte de nuestro especial: las que más vuelos programaron en el mundo y las que más pasajeros "
   "llevaron dentro de la Argentina. Deslizá 👉\n\n¿Con cuál volaste este año? Dejanos tu comentario.\n\n"
   "¡Feliz año nuevo! 🥂", ["#aerolineas", "#aviones"])

seccion("2027-01-01-especial-5-hoteles", "ene", "2027-01-01", "13:00", "Los hoteles más elegidos por los viajeros", [
    portada("livigno", "Los hoteles más elegidos por los viajeros", 5, tam=104),
    top("bandung", 1, "Del mundo", "G.H. Universal Hotel", "Bandung, Indonesia", tam=100),
    top("gramado", 2, "Del mundo", "Colline de France", "Gramado, Brasil", "N.º 1", "de Latinoamérica", tam=104),
    top("livigno", 3, "Del mundo", "Sporting Family", "Livigno, Italia", tam=104),
    top("londres", 4, "Del mundo", "Royal Lancaster", "Londres, Reino Unido", tam=104),
    top("sisters", 5, "Del mundo", "FivePine Lodge", "Oregon, Estados Unidos", tam=104),
    cierre("¿En cuál te quedarías?", "Contanos en los comentarios.<br>Mañana: las experiencias más elegidas.",
           "Tripadvisor Travelers' Choice 2026 (reseñas de 2025)."),
], "Los hoteles que más eligieron los viajeros 🏨\n\n"
   "Arrancamos el año con la quinta parte de nuestro especial: los mejores hoteles del mundo según las reseñas "
   "de los viajeros. ¡El segundo está muy cerca nuestro! Deslizá 👉\n\n"
   "🥇 G.H. Universal Hotel, Bandung (Indonesia)\n"
   "🥈 Colline de France, Gramado (Brasil): además, el mejor de Latinoamérica\n"
   "🥉 Sporting Family, Livigno (Italia)\n"
   "4️⃣ Royal Lancaster, Londres (Reino Unido)\n"
   "5️⃣ FivePine Lodge, Oregon (Estados Unidos)\n\n"
   "¿En cuál te quedarías? Dejanos tu comentario.",
   ["#hoteles", "#tripadvisor"])

seccion("2027-01-02-especial-6-experiencias", "ene", "2027-01-02", "19:00", "Las experiencias más elegidas", [
    portada("porto", "Las experiencias más elegidas", 6, tam=110, pos="30% center"),
    top("porto", 1, "Del mundo", "Porto", "Portugal · The Unvanquished Tour"),
    top("miyajima", 2, "Del mundo", "Miyajima", "Japón · Un día con Hiroshima"),
    top("sagrada", 3, "Del mundo", "Barcelona", "España · Sagrada Familia y Park Güell"),
    top("silfra", 1, "Una vez en la vida", "Silfra", "Islandia · Snorkel entre dos placas tectónicas"),
    cierre("¿Cuál harías?", "Contanos en los comentarios.<br>Mañana: el deporte y la música que más nos movieron.",
           "Tripadvisor Travelers' Choice 2026, experiencias."),
], "Las experiencias más elegidas del mundo 🧭\n\n"
   "Sexta parte de nuestro especial: las excursiones y actividades mejor valoradas por los viajeros en 2026. "
   "Deslizá 👉\n\n"
   "🥇 Porto (Portugal): The Unvanquished Tour\n"
   "🥈 Japón: Hiroshima y Miyajima en un día\n"
   "🥉 Barcelona (España): la ciudad en un día, con la Sagrada Familia y el Park Güell\n"
   "⭐ La n.º 1 «una vez en la vida»: snorkel en Silfra (Islandia), entre dos placas tectónicas\n\n"
   "¿Cuál harías primero? Dejanos tu comentario.", ["#experiencias", "#porto"])

seccion("2027-01-03-especial-7-entretenimiento", "ene", "2027-01-03", "13:00", "El deporte y la música que más movieron", [
    portada("azteca", "Viajar para alentar", 7, bajada="El deporte y la música que más gente movieron", pos="88% center"),
    top("metlife", "", "Récord de público", "Mundial 2026", "", "6,8 M", "de espectadores"),
    top("haas", "", "Temporada récord", "Fórmula 1", "", "7,2 M", "de espectadores"),
    top("cortina", "", "Juegos de Invierno", "Milano Cortina 2026", "Italia", "63%", "del público llegó<br>del exterior", tam=100),
    top("concierto", "", "Las giras del año", "Recitales", "BTS · Bruno Mars · The Weeknd · Bad Bunny · Harry Styles"),
    cierre("¿A qué viajarías?", "¿Un partido, una carrera o un recital?<br>Mañana: los destinos exóticos que más crecen.",
           "FIFA. Fórmula 1, balance de la temporada 2026. olympics.com. Pollstar, giras de noviembre de 2025 "
           "a noviembre de 2026 (vía AP). Videos ilustrativos.", " La foto del recital es del Color Fest 2025 (Italia), a modo ilustrativo."),
], "El deporte y la música que más gente hicieron viajar ⚽🏁🎶\n\n"
   "Séptima parte de nuestro especial: el Mundial con más público de la historia, la temporada récord de la "
   "Fórmula 1, los Juegos de Invierno y las giras que más entradas vendieron. Deslizá 👉\n\n"
   "⚽ Mundial 2026: 6.810.966 espectadores. Solo la final, en el MetLife "
   "Stadium, reunió a 80.663 personas.\n"
   "🏁 Fórmula 1: 7,2 millones de espectadores en la temporada. Los Grandes Premios con más público: "
   "Silverstone (564.000), Melbourne (484.000) y Madrid (350.000).\n"
   "⛷️ Milano Cortina 2026: 1,3 millones de entradas vendidas, y el 63% del público llegó del exterior.\n\n"
   "¿Viajaste para ver un partido, una carrera o un recital? Dejanos tu comentario.", ["#turismodeportivo", "#recitales"])

seccion("2027-01-04-especial-8-exoticos", "ene", "2027-01-04", "13:00", "Los destinos exóticos que más crecen", [
    portada("kioto", "Los destinos exóticos que más crecen", 8),
    lam("tokio", "Japón", "Tokio: +155%. Japón pasó de 1,2%<br>a 2,2% de las reservas.", pos="55% center"),
    lam("johannesburgo", "Johannesburgo", "El lejano que más creció:<br>+175% de reservas.", encuadre=True),
    lam("watarun", "Bangkok", "+107% de reservas.", pos="35% center"),
    lam("cairo", "El Cairo", "+98% de reservas."),
    lam("seul", "Seúl", "+84% de reservas."),
    lam("chefchaouen", "Marruecos", "Con Egipto y Sudáfrica,<br>en el radar 2027."),
    cierre("¿A dónde te animás en 2027?", "Contanos tu destino soñado<br>y lo pensamos juntos.",
           "GuruWalk, reservas de argentinos. Despegar, primer semestre de 2025 frente a 2024 (último dato publicado). "
           "Tip Travel, tendencias 2026-2027."),
], "Cada vez nos animamos a ir más lejos 🌏\n\n"
   "Cerramos nuestro especial con los destinos exóticos que más crecen entre los argentinos: Japón a la cabeza, "
   "y Asia y África cada vez más cerca. Deslizá 👉\n\n"
   "¿Cuál es el destino lejano que soñás conocer? Dejanos tu comentario y lo pensamos juntos para 2027.",
   ["#japon", "#destinosexoticos"])


NOMBRES = {"rio": "Río", "copacabana": "Copacabana", "puertomadero": "Puerto Madero", "llaollao": "Llao Llao",
           "saona": "Isla Saona", "aerolineas": "Aerolíneas Argentinas", "avion_aa": "American Airlines", "show": "show",
           "castor": "Montes Martial", "cairo": "El Cairo", "londres": "Londres", "watarun": "Wat Arun", "kioto": "Kioto",
           "tokio": "Tokio", "chefchaouen": "Chefchaouen", "azteca": "Estadio Azteca", "metlife": "MetLife Stadium",
           "haas": "Silverstone", "cortina": "Cortina", "gramado": "Gramado", "bandung": "Bandung", "livigno": "Livigno",
           "sisters": "Oregon", "porto": "Porto", "miyajima": "Miyajima", "sagrada": "Sagrada Familia", "silfra": "Silfra",
           "bangkok_noche": "Bangkok", "laax": "LAAX", "valthorens": "Val Thorens", "catedral": "Cerro Catedral", "lenas": "Las Leñas",
           "united": "United", "jetsmart": "JetSMART", "seul": "Seúl", "floripa": "Florianópolis", "madrid": "Madrid",
           "puntacana": "Punta Cana", "miami": "Miami", "hongkong": "Hong Kong", "macao": "Macao", "estambul": "Estambul",
           "concierto": "recital", "latam": "LATAM", "johannesburgo": "Johannesburgo"}


def creditos(pid):
    vistos, partes = [], []
    for d in SECCIONES[pid]["laminas"]:
        n = d.get("_foto")
        if n and n not in vistos:
            vistos.append(n)
            c = FUENTES[n]
            partes.append(f"{d['titulo'] if n not in NOMBRES else NOMBRES[n]} — {c['autor']} ({c['licencia']})")
    return "; ".join(partes) + ". Vía Wikimedia Commons."


def faltantes(pid):
    return sorted({d["_foto"] for d in SECCIONES[pid]["laminas"] if d.get("_foto") and not f(d["_foto"]).exists()}
                  | {d["_foto"] for d in SECCIONES[pid]["laminas"] if d.get("_foto") and d["_foto"] not in FUENTES})


def datos_render(pid):
    out = []
    for d in SECCIONES[pid]["laminas"]:
        d = dict(d)
        if "_fuentes" in d:
            fuentes, extra = d.pop("_fuentes"), d.pop("_extra")
            medios = "<b>Videos</b><br>Pexels." + FOTO_EN_VIDEO.get(pid, "") if pid in CON_VIDEO else "<b>Fotos</b><br>" + creditos(pid) + extra
            d["creditos"] = ["<b>Fuentes</b><br>" + fuentes, medios]
        d = {k: (v.as_uri() if isinstance(v, Path) else v) for k, v in d.items() if not k.startswith("_")}
        out.append(d)
    return out


def caption(pid):
    s = SECCIONES[pid]
    return s["texto"] + "\n\n" + CONTACTO + "\n\n" + ((PIE_VIDEO.replace("Videos de Pexels", "Videos de Pexels y fotos con licencia") if pid in FOTO_EN_VIDEO else PIE_VIDEO) if pid in CON_VIDEO else PIE)


if __name__ == "__main__":
    solo = set(sys.argv[1:])
    for pid in SECCIONES:
        if solo and pid not in solo:
            continue
        falta = faltantes(pid)
        if falta:
            print("FALTAN fotos", pid, falta, flush=True)
            continue
        carpeta = MES / "piezas" / pid
        carpeta.mkdir(parents=True, exist_ok=True)
        for viejo in carpeta.glob("*.png"):
            viejo.unlink()
        for i, (crudo, d) in enumerate(zip(SECCIONES[pid]["laminas"], datos_render(pid)), 1):
            render_png(plantilla(crudo), d, carpeta / f"{i:02d}-lamina_foto.png")
        print("render", pid, flush=True)
