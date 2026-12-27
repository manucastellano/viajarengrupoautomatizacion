"""Especial de fin de año "El 2026 en viajes" (4 carruseles + 4 historias), pedido por Manuel el 27/12.

Uso: .venv/bin/python meses/2026-12/generar_especial_2026.py
Datos buscados el 27/12/2026; cada lámina lleva su fuente al pie:
- Argentina: balance 2026 de Almundo (Mercado, Perfil, Agencia Nova, 22-23/12/2026); cabotaje: informes ANAC
  de noviembre 2026 publicados por Aviación News; shows: carteleras 2026 (Vía País, Time Out).
- Mundo: Euromonitor (llegadas 2025, último ranking publicado); OAG (vuelos programados, diciembre 2026);
  Tripadvisor Travelers' Choice 2026 (hoteles 09/06/2026, experiencias 28/04/2026); Pollstar 2026 (AP, 11/12/2026);
  Despegar (por país).
- Deportes y nieve: FIFA (asistencia Mundial 2026); Qualy vía EFE (unos 50.000 argentinos, estimación privada);
  F1 (balance 2026); olympics.com (Milano Cortina); World Ski Awards 2026; prensa argentina (temporada de nieve).
- Exóticos: GuruWalk (Japón); Despegar (1.er semestre 2025 vs 2024); Tip Travel (tendencias).
Las fotos van en material/stock/2026-12/ con su crédito en fuentes-nuevas.json.
"""
import json
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from veg.modelos import Pieza  # noqa: E402
from veg.render import render_png  # noqa: E402
from veg.revisor import revisar  # noqa: E402

HOY = date(2026, 12, 27)
MES = RAIZ / "meses" / "2026-12"
STOCK = RAIZ / "material" / "stock" / "2026-12"
FUENTES = json.loads((MES / "fuentes-nuevas.json").read_text(encoding="utf-8"))
HT = ["#viajarengrupo", "#viajesgrupales", "#agenciadeviajes", "#resumen2026"]
NOTA = "\n\n———\nNota de producción (no copiar en Instagram):\n"
CONTACTO = "📲 El WhatsApp de Bettina está en el link de nuestro perfil."
ETQ = "Especial · El 2026 en viajes"


def foto(n):
    return STOCK / f"{n}.jpg" if n in FUENTES and (STOCK / f"{n}.jpg").exists() else None


def credito(n):
    if not foto(n):
        return ""
    c = FUENTES[n]
    return f"Foto: {c['autor']} ({c['licencia']}), vía Wikimedia Commons."


def portada(titulo, n_foto, parte):
    if foto(n_foto):
        return ("lamina", {"titulo": titulo, "etiqueta": f"{ETQ} · {parte}", "foto": foto(n_foto), "posicion": "abajo"})
    return ("lamina", {"titulo": titulo, "etiqueta": f"{ETQ} · {parte}", "oscuro": True})


def ranking(etiqueta, titulo, items, fuente, nota="", oscuro=False, tam=92):
    return ("lamina_ranking", {"etiqueta": etiqueta, "titulo": titulo, "fuente": f"Fuente: {fuente}",
                               "items": [{"n": n, "t": t, "d": d} for n, t, d in items], "nota": nota,
                               "oscuro": oscuro, "tam": tam})


def cierre(titulo, texto):
    return ("lamina", {"titulo": titulo, "etiqueta": "Escribinos", "oscuro": True, "texto": texto})


def con_credito(texto, n_foto):
    c = credito(n_foto)
    return texto + ("\n\n" + c if c else "")


piezas, renders = [], {}

# ---------------- 1/4 Argentina (28/12) ----------------
arg = Pieza(
    id="2026-12-28-carrusel-especial-argentina", fecha=date(2026, 12, 28), hora="19:00", formato="carrusel",
    pilar="educativo", tema="Especial 2026: viajeros argentinos", titulo="El 2026 de los argentinos",
    texto=con_credito(
        "¿A dónde viajamos los argentinos en 2026? 🇦🇷✈️\n\n"
        "Arrancamos nuestro especial de fin de año con los destinos más elegidos, los que más crecieron, "
        "cómo se repartió el cielo argentino y los shows que movieron al país. Deslizá 👉\n\n"
        "¿Y vos? Dejanos tu comentario: ¿a dónde viajaste este año?\n\n"
        "Guardalo y mañana seguimos con el mundo y Latinoamérica.\n\n" + CONTACTO, "rio")
    + NOTA + "Especial 2026, parte 1 de 4. Fuentes al pie de cada lámina (balances publicados del 22 al 25/12). "
    "Revisar el día de la publicación que no haya cifras nuevas de ANAC para diciembre.",
    hashtags=HT + ["#argentinosviajeros", "#riodejaneiro"],
)
renders[arg.id] = [
    portada("Así viajamos los argentinos en 2026", "rio", "1/4"),
    ranking("Destinos internacionales", "Los más elegidos", [
        ("1", "Río de Janeiro", "cerca del 12% de los pasajeros"), ("2", "Madrid", "9%"),
        ("3", "Punta Cana", ""), ("4", "Miami", ""), ("5", "Florianópolis", "")],
        "Almundo, balance 2026 de vuelos al exterior."),
    ranking("Dentro del país", "Los más elegidos", [
        ("1", "Buenos Aires", "32% de los pasajeros de vuelos internos"), ("2", "Bariloche", ""),
        ("3", "Puerto Iguazú", ""), ("4", "Córdoba", ""), ("5", "Mendoza", "")],
        "Almundo, balance 2026 de vuelos de cabotaje.", oscuro=True),
    ranking("Los que más crecieron", "Los destinos en alza", [
        ("↑", "Bayahíbe, Rep. Dominicana", "+140%"), ("↑", "Aruba", "+97%"), ("↑", "Recife, Brasil", "+79%"),
        ("↑", "Salta", "+58%"), ("↑", "Ushuaia", "+39%")],
        "Almundo, ventas 2026 frente a 2025."),
    ranking("El cielo argentino", "Quién voló más", [
        ("1", "Aerolíneas Argentinas", "69% de los pasajeros de cabotaje en noviembre"),
        ("2", "JetSMART", "29%")],
        "ANAC, noviembre de 2026 (vía Aviación News).",
        nota="Entre las dos llevaron a casi todos los pasajeros de cabotaje del país.", oscuro=True),
    ranking("Música en vivo", "Shows que movieron al país", [
        ("♪", "Bad Bunny", "tres estadios en River, en febrero"), ("♪", "Lollapalooza Argentina", "marzo"),
        ("♪", "Rosalía", "cuatro Movistar Arena, en agosto"), ("♪", "Primavera Sound", "noviembre")],
        "carteleras 2026 (Vía País, Time Out Buenos Aires)."),
    cierre("¿A dónde viajaste en 2026?", "Contanos en los comentarios. Mañana: el mundo y Latinoamérica."),
]
piezas.append(arg)

# ---------------- 2/4 Mundo y Latinoamérica (29/12) ----------------
mundo = Pieza(
    id="2026-12-29-carrusel-especial-mundo", fecha=date(2026, 12, 29), hora="19:00", formato="carrusel",
    pilar="educativo", tema="Especial 2026: el mundo", titulo="El 2026 en el mundo",
    texto=con_credito(
        "El mundo también eligió 🌍\n\n"
        "Segunda parte de nuestro especial: las ciudades que más turistas recibieron, las aerolíneas con más "
        "vuelos, el mejor hotel del mundo según los viajeros (¡el segundo está muy cerca nuestro!), las "
        "experiencias más valoradas y las giras que más entradas vendieron. Deslizá 👉\n\n"
        "¿Cuál te sorprendió más? Dejanos tu comentario.\n\n" + CONTACTO, "porto")
    + NOTA + "Especial 2026, parte 2 de 4. Ciudades: es el último ranking de Euromonitor (llegadas de 2025), "
    "por eso la lámina lo aclara. Aerolíneas: OAG mide vuelos programados en diciembre de 2026.",
    hashtags=HT + ["#tripadvisor", "#porto"],
)
renders[mundo.id] = [
    portada("El 2026 en viajes: el mundo", "porto", "2/4"),
    ranking("Ciudades", "Las que más turistas recibieron", [
        ("1", "Bangkok", "30,3 millones de visitantes"), ("2", "Hong Kong", ""), ("3", "Londres", ""),
        ("4", "Macao", ""), ("5", "Estambul", "")],
        "Euromonitor, último ranking publicado (llegadas internacionales de 2025).", tam=82),
    ranking("Aerolíneas", "Las que más vuelan", [
        ("1", "American Airlines", "198.917 vuelos en diciembre"), ("2", "United Airlines", "156.014"),
        ("9", "LATAM", "55.190: la única latinoamericana del top 10")],
        "OAG, vuelos programados en diciembre de 2026.", oscuro=True),
    ranking("Hoteles", "Los mejores, según los viajeros", [
        ("1", "G.H. Universal Hotel", "Bandung, Indonesia"),
        ("2", "Hotel Colline de France", "Gramado, Brasil: el mejor de Latinoamérica"),
        ("3", "Hotel Sporting Family", "Livigno, Italia"), ("4", "Royal Lancaster", "Londres"),
        ("5", "FivePine Lodge & Spa", "Oregon, Estados Unidos")],
        "Tripadvisor Travelers' Choice 2026 (reseñas de 2025).", tam=82),
    ranking("Experiencias", "Las más valoradas del mundo", [
        ("1", "The Unvanquished Tour", "Porto, Portugal"), ("2", "Hiroshima y Miyajima en un día", "Japón"),
        ("3", "Barcelona en un día", "Sagrada Familia, Park Güell y casco antiguo")],
        "Tripadvisor Travelers' Choice 2026.",
        nota="Y la experiencia «una vez en la vida» n.º 1: snorkel en Silfra, Islandia, entre dos placas tectónicas.",
        oscuro=True, tam=82),
    ranking("Música", "Las giras que más vendieron", [
        ("1", "BTS", "unos 3,8 millones de entradas"), ("2", "Bruno Mars", "más de 4 millones de entradas"),
        ("3", "The Weeknd", ""), ("4", "Bad Bunny", ""), ("5", "Harry Styles", "")],
        "Pollstar, giras de noviembre de 2025 a noviembre de 2026 (vía AP).",
        nota="Y en 2027, nosotros vamos a Liverpool tras los pasos de The Beatles."),
    ranking("Latinoamérica", "Los destinos en alza en cada país", [
        ("🇦🇷", "Argentinos", "Río de Janeiro, primero entre los internacionales"),
        ("🇲🇽", "Mexicanos", "Tulum, el que más creció en búsquedas"),
        ("🇨🇴", "Colombianos", "Miami, el de mayor crecimiento")],
        "Despegar, datos de cada país en 2026.", oscuro=True, tam=82),
    cierre("¿Cuál te sorprendió?", "Contanos en los comentarios. Mañana: deportes y nieve."),
]
piezas.append(mundo)

# ---------------- 3/4 Deportes y nieve (30/12) ----------------
dep = Pieza(
    id="2026-12-30-carrusel-especial-deportes", fecha=date(2026, 12, 30), hora="13:00", formato="carrusel",
    pilar="educativo", tema="Especial 2026: deportes y nieve", titulo="Viajar para alentar",
    texto=con_credito(
        "En 2026 viajamos para alentar ⚽🏁⛷️\n\n"
        "Tercera parte del especial: el Mundial con más público de la historia, la temporada récord de la "
        "Fórmula 1, los Juegos de Invierno y los centros de ski que marcaron el año, en el mundo y en "
        "Argentina. Deslizá 👉\n\n"
        "¿Viajaste para ver algún partido o una carrera? Dejanos tu comentario.\n\n" + CONTACTO, "estadio")
    + NOTA + "Especial 2026, parte 3 de 4. Mundial: la cifra de 50.000 argentinos es una estimación de la "
    "consultora Qualy (otras fuentes dan entre 30.000 y 300.000); el texto dice «unos». No mencionar el "
    "resultado de la final. Va a las 13:00 porque a las 19:00 sale el carrusel de ETIAS.",
    hashtags=HT + ["#turismodeportivo", "#ski"],
)
renders[dep.id] = [
    portada("Viajar para alentar: el 2026 en las tribunas", "estadio", "3/4"),
    ranking("Mundial 2026", "El de más público de la historia", [
        ("⚽", "6.810.966 espectadores", "récord histórico en Estados Unidos, México y Canadá"),
        ("🇦🇷", "Unos 50.000 argentinos", "viajaron a alentar a la Selección, según una estimación privada"),
        ("🏟", "80.663 personas en la final", "en el MetLife Stadium, con la hinchada argentina presente")],
        "FIFA; Qualy (vía EFE).", tam=82),
    ranking("Fórmula 1", "Temporada récord", [
        ("🏁", "7,2 millones de espectadores", "la cifra más alta de su historia"),
        ("1", "Silverstone, Reino Unido", "564.000 personas, el Gran Premio con más público"),
        ("•", "Melbourne, Australia", "484.000"), ("•", "Madrid, España", "350.000")],
        "Fórmula 1, balance de la temporada 2026.", oscuro=True, tam=82),
    ranking("Juegos Olímpicos de Invierno", "Milano Cortina 2026", [
        ("🎟", "1,3 millones de entradas", "casi el 88% de las disponibles"),
        ("🌍", "63% del público", "llegó desde el exterior")],
        "olympics.com."),
    ranking("Nieve en el mundo", "Los mejores centros de ski", [
        ("1", "Val Thorens, Francia", "mejor centro de ski del mundo, por 11.ª vez"),
        ("★", "LAAX, Suiza", "mejor centro de freestyle y snowboard"),
        ("★", "W Verbier, Suiza", "mejor hotel de ski")],
        "World Ski Awards 2026.", oscuro=True, tam=82),
    ranking("Nieve en Argentina", "Los que marcaron la temporada", [
        ("❄", "Cerro Catedral, Bariloche", "el más convocante del país"),
        ("❄", "Cerro Castor, Ushuaia", "24% más de visitantes en el arranque"),
        ("❄", "Las Leñas, Mendoza", "unos 2.000 visitantes por día el fin de semana del 9 de julio")],
        "prensa argentina sobre la temporada de invierno 2026.", tam=82),
    cierre("¿Para qué viajarías?", "¿Un partido, una carrera o la nieve? Contanos. Mañana: los destinos lejanos."),
]
piezas.append(dep)

# ---------------- 4/4 Exóticos (31/12) ----------------
exo = Pieza(
    id="2026-12-31-carrusel-especial-exoticos", fecha=date(2026, 12, 31), hora="13:00", formato="carrusel",
    pilar="educativo", tema="Especial 2026: destinos lejanos", titulo="Los destinos lejanos",
    texto=con_credito(
        "Cada vez nos animamos a ir más lejos 🌏\n\n"
        "Cerramos nuestro especial con los destinos exóticos que más crecen entre los argentinos: Japón a la "
        "cabeza, y Asia y África cada vez más cerca. Deslizá 👉\n\n"
        "¿Cuál es el destino lejano que soñás conocer? Dejanos tu comentario y lo pensamos juntos para 2027.\n\n"
        "¡Feliz año nuevo! 🥂\n\n" + CONTACTO, "kioto")
    + NOTA + "Especial 2026, parte 4 de 4. La lámina de crecimientos usa datos de Despegar del primer semestre "
    "de 2025 (lo aclara al pie): no hay cifras de 2026 publicadas. Si Manuel pasa las salidas de VEG más "
    "vendidas en 2026, se suma una lámina antes del cierre.",
    hashtags=HT + ["#japon", "#destinosexoticos"],
)
renders[exo.id] = [
    portada("Cada vez más lejos: los destinos exóticos", "kioto", "4/4"),
    ranking("El que más creció", "Japón, el destino del momento", [
        ("🇯🇵", "De 1,2% a 2,2%", "de las reservas de viajeros argentinos en un año"),
        ("⛩", "Tokio y Kioto", "las ciudades japonesas más reservadas")],
        "GuruWalk, reservas de argentinos."),
    ranking("Los lejanos en alza", "Cuánto crecieron", [
        ("1", "Johannesburgo", "+175%"), ("2", "Tokio", "+155%"), ("3", "Bangkok", "+107%"),
        ("4", "El Cairo", "+98%"), ("5", "Seúl", "+84%")],
        "Despegar, primer semestre de 2025 frente a 2024 (último dato publicado).", oscuro=True),
    ranking("En el radar para 2027", "Los que se vienen", [
        ("🌍", "Marruecos, Egipto y Sudáfrica", "para quienes ya conocen los clásicos"),
        ("🌏", "Tailandia, Vietnam e Indonesia", "el sudeste asiático sigue creciendo")],
        "Tip Travel, tendencias 2026-2027."),
    cierre("¿A dónde te animás en 2027?", "Contanos tu destino soñado. ¡Feliz año nuevo!"),
]
piezas.append(exo)

# ---------------- Historias de adelanto (10:00 de cada día) ----------------
ADELANTOS = [
    ("2026-12-28", "¿Cuál fue el destino n.º 1 de los argentinos en 2026?", "rio", "a las 19"),
    ("2026-12-29", "¿Sabés cuál es el mejor hotel de Latinoamérica?", "porto", "a las 19"),
    ("2026-12-30", "¿Cuántas personas fueron al Mundial 2026?", "estadio", "a las 13"),
    ("2026-12-31", "¿Cuál es el destino lejano que más creció?", "kioto", "a las 13"),
]
for f_, pregunta, n_foto, hora in ADELANTOS:
    h = Pieza(
        id=f"{f_}-historias-especial", fecha=date.fromisoformat(f_), hora="10:00", formato="historias",
        pilar="educativo", tema="Especial 2026: adelanto", titulo=pregunta,
        texto="Adelanto del especial «El 2026 en viajes»."
        + NOTA + f"Subir tal cual. La respuesta está en el carrusel de hoy {hora}. Si Bettina quiere, puede "
        "sumar desde el celular un sticker de pregunta o de encuesta, y a la tarde compartir el carrusel.",
    )
    piezas.append(h)
    datos = {"etiqueta": ETQ, "titulo": pregunta, "texto": f"La respuesta, hoy {hora} en nuestro feed 👀",
             "posicion": "abajo", "credito": credito(n_foto)}
    if foto(n_foto):
        datos["foto"] = foto(n_foto)
    renders[h.id] = [("historia", datos)]

for p in piezas:
    if p.formato != "historias":
        print(p.id, "caracteres:", len(p.texto.partition(NOTA)[0]))
problemas = {p.id: v for p in piezas if (v := revisar(p, None, HOY))}
if problemas:
    print(json.dumps(problemas, ensure_ascii=False, indent=2))
    raise SystemExit("Hay piezas con problemas: no se renderiza nada.")
(MES / "piezas-especial-2026.json").write_text(
    json.dumps([p.__dict__ | {"fecha": p.fecha.isoformat()} for p in piezas], ensure_ascii=False, indent=2, default=str),
    encoding="utf-8")
solo = set(sys.argv[1:])
for pid, laminas in renders.items():
    if solo and pid not in solo:
        continue
    for i, (plantilla, datos) in enumerate(laminas, 1):
        render_png(plantilla, datos, MES / "piezas" / pid / f"{i:02d}-{plantilla}.png")
    print("render", pid, len(laminas), flush=True)
