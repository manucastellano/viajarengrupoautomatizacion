"""Carruseles de enero 2027 con el estilo de los tops del especial (pedido de Manuel, 02/01/2027).

Un video por lámina, un título grande y un dato corto; el detalle va en el texto del posteo. Los datos son los
verificados el 22/12/2026 (ver contenido.py), salvo los feriados (calculados de la Ley 27.399, ver FERIADOS).

Uso:
  .venv/bin/python meses/2027-01/enero_video.py render [id ...]       láminas PNG de vista previa (fotos con licencia)
  .venv/bin/python meses/2027-01/enero_video.py videos <carpeta> [id ...]
      Monta los videos de Pexels que manda Manuel. Nombre: <clave>-<lámina>.mp4 (por ejemplo norte-02.mp4).
      Lámina sin video: paneo lento de su foto con licencia (con crédito). Lámina sin video ni foto: queda en JPG.
      Sale publicar/<id>/NN.mp4 o NN.jpg y publicar/<id>/caption.txt.
  .venv/bin/python meses/2027-01/enero_video.py lista                 lista de videos para buscar en Pexels
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from veg.programas import color  # noqa: E402
from veg.render import render_png  # noqa: E402

MES = RAIZ / "meses" / "2027-01"
FOTOS = json.loads((MES / "fotos.json").read_text(encoding="utf-8"))
DUR = 7
CONTACTO = "📲 El WhatsApp de Bettina está en el link de nuestro perfil."
NOTA = "\n\n———\nNota de producción (no copiar en Instagram):\n"
BASE = ["#viajarengrupo", "#viajesgrupales", "#agenciadeviajes"]
NORTE = BASE + ["#nortedeespaña", "#españa"]
BEATLES = BASE + ["#thebeatles", "#liverpool"]

# Fines de semana largos 2027 con feriados INAMOVIBLES (Ley 27.399). Pascua 2027: domingo 28/3 (cálculo de
# calendario), así que Carnaval cae lunes 8 y martes 9 de febrero y Viernes Santo el 26/3. El jueves 25/3 es día
# no laborable (el empleador decide). Los trasladables y los días no laborables turísticos de 2027 no se
# confirmaron al 02/01/2027: NO van en la pieza.


def portada(foto, titulo, sub="", bajada="Deslizá 👉", **kw):
    return {"foto": foto, "titulo": titulo, "sub": sub, "bajada": bajada, "handle": True, "_plantilla": "lamina_foto",
            **kw}


def top(foto, puesto, chip, titulo, lugar="", dato="", dato_txt="", **kw):
    return {"foto": foto, "puesto": puesto, "chip": chip, "titulo": titulo, "lugar": lugar, "dato": dato,
            "dato_txt": dato_txt, "_plantilla": "lamina_top", **kw}


def cierre(titulo, pregunta, fuentes=""):
    return {"titulo": titulo, "pregunta": pregunta, "handle": True, "_fuentes": fuentes, "_plantilla": "lamina_foto",
            "_cierre": True}


# clave -> pieza. "busca" es lo que Manuel busca en Pexels para cada lámina (None = no hace falta video).
PIEZAS = {}


# Diseño según el tipo de pieza (pedido de Manuel, 02/01/2027), dentro de las reglas del manual: la cinta de 26 px y
# el fondo del cierre llevan el color del programa; las ventas llevan logo y "Leg. 19725"; las educativas cierran
# en salvia con texto verde. La insignia de la portada dice qué tipo de pieza es.
TIPOS = {
    "grupal": {"insignia": "Salida grupal acompañada", "logo": True, "letra": "Viajar en Grupo · Leg. 19725"},
    "paquete": {"insignia": "Paquete", "logo": True,
                "letra": "Leg. 19725 · Precios sujetos a disponibilidad y cambio"},
    "informativo": {"insignia": "Dato de viaje"},
    "educativo": {"insignia": "Guía práctica · Guardalo", "claro": True},
}
SALVIA = "#c8ceb5"


def pieza(clave, pid, fecha, hora, titulo, laminas, busca, texto, hashtags, nota="", reemplaza=None,
          tipo="informativo", programa="destinos", insignia=None):
    assert len(laminas) == len(busca) + 1, clave  # el cierre no lleva video
    t = TIPOS[tipo]
    cinta = color(programa)
    for i, d in enumerate(laminas):
        d["cinta"] = cinta
        if i == 0:
            d["insignia"] = insignia or t["insignia"]
            d["logo"] = t.get("logo", False)
        if d.get("_cierre"):
            d["fondo"] = SALVIA if t.get("claro") else cinta
            d["claro"] = t.get("claro", False)
            d["logo"] = t.get("logo", False)
            d["letra"] = t.get("letra", "")
    PIEZAS[clave] = {"id": pid, "fecha": fecha, "hora": hora, "titulo": titulo, "laminas": laminas, "busca": busca,
                     "texto": texto, "hashtags": hashtags, "nota": nota, "reemplaza": reemplaza, "tipo": tipo,
                     "programa": programa}


pieza("norte", "2027-01-04-carrusel-norte-regiones", "2027-01-04", "19:00", "El Norte de España en 6 paradas", [
    portada("gaztelugatxe", "El Norte de España en 6 paradas", "24 de mayo al 10 de junio de 2027",
            "Deslizá y elegí tu favorita", tam=112),
    top("santiago", 1, "Galicia", "Santiago", "La meta del Camino"),
    top("covadonga_b", 2, "Asturias", "Covadonga", "Lagos de montaña y sidra"),
    top("santillana", 3, "Cantabria", "Santillana del Mar", "Pueblos de piedra", tam=100),
    top("bilbao", 4, "País Vasco", "Bilbao", "El Guggenheim, la costa y los pintxos"),
    top(None, 5, "Navarra", "Pamplona", "Sus plazas y su casco antiguo"),
    top("rioja", 6, "La Rioja", "Viñedos", "Bodegas con degustación"),
    cierre("¿Querés saber más?", "Sumate a nuestro webinar informativo de enero.<br>Comentá NORTE y te avisamos la fecha.",
           "Salida Norte de España con los 5 sentidos, de Viajar en Grupo (Leg. 19725)."),
], ["costa del País Vasco o San Juan de Gaztelugatxe (portada)", "Santiago de Compostela, la catedral",
    "Picos de Europa o lagos de Covadonga", "Santillana del Mar o un pueblo de piedra de Cantabria",
    "Bilbao, el Museo Guggenheim", "Pamplona, el casco antiguo o una plaza", "viñedos de La Rioja"],
   "Si te dijéramos que en mayo recorrés el norte de España sin hacer y deshacer la valija cada día… ¿te sumás? 💚\n\n"
   "Cinco bases de tres noches y seis regiones para disfrutar con calma. Deslizá 👉\n\n"
   "1️⃣ Galicia: Santiago de Compostela, la meta del Camino\n"
   "2️⃣ Asturias: los lagos de Covadonga y la sidra escanciada\n"
   "3️⃣ Cantabria: pueblos de piedra como Santillana del Mar\n"
   "4️⃣ País Vasco: el Guggenheim, la costa y los pintxos\n"
   "5️⃣ Navarra: Pamplona y sus plazas\n"
   "6️⃣ La Rioja: viñedos y bodegas con degustación\n\n"
   "Salimos el 24 de mayo y volvemos el 10 de junio de 2027, y viajo con ustedes. USD 9.680 final por persona, "
   "sin sorpresas (Viajar en Grupo, Leg. 19725).\n\n"
   "¿Querés saber más? En enero hacemos un webinar informativo sobre el viaje: comentá NORTE y te avisamos la fecha.",
   NORTE + ["#viajaraespaña", "#galicia", "#paisvasco"], tipo="grupal", programa="espana",
   nota="Precio USD 9.680 final confirmado por Manuel el 23/12/2026 (vale 15 días: hasta el 07/01/2027). Si se "
   "reprograma después del 07/01, volver a confirmarlo antes de publicar. Webinar: fecha tentativa 22/01/2027 "
   "(Manuel, 02/01), sin confirmar: la fecha no se publica hasta que Manuel la confirme.")

pieza("concha", "2027-01-06-carrusel-concha", "2027-01-06", "19:00", "¿Por qué una concha?", [
    portada("santiago", "¿Por qué la concha es el símbolo del Camino?", tam=104),
    top(None, "", "Desde el siglo XI", "La vieira", "El símbolo del peregrino", "s. XI", "casi mil años<br>de historia"),
    top(None, 1, "La leyenda", "Un caballero", "Salió del mar cubierto de conchas"),
    top(None, 2, "La prueba", "Desde la costa", "La traían para demostrar que habían llegado"),
    top(None, 3, "El misterio", "Nadie lo sabe", "Su origen exacto sigue en discusión"),
    cierre("¿La buscamos juntas?", "Santiago está en nuestro<br>Norte de España 2027.",
           "Universidad Complutense de Madrid; ViveCamino."),
], ["Catedral de Santiago de Compostela (portada)", "una concha de vieira, por ejemplo en una mochila o un mojón",
    "el mar de Galicia, olas o costa", "peregrinos caminando el Camino de Santiago",
    "un camino de tierra o un mojón del Camino"],
   "Seguro la viste en mochilas, mojones y hasta en el piso de Santiago 🐚 ¿Pero sabés por qué la concha es el "
   "símbolo del Camino?\n\nLa verdad es que nadie lo sabe con certeza. Deslizá 👉\n\n"
   "🐚 Desde el siglo XI la concha de vieira identifica a quienes peregrinan a Santiago.\n"
   "1️⃣ La leyenda: un caballero salió del mar cubierto de conchas al paso de la barca que llevaba los restos del "
   "apóstol.\n"
   "2️⃣ La prueba: se cree que los peregrinos la traían de la costa gallega para demostrar que habían llegado.\n"
   "3️⃣ El misterio: su origen exacto sigue en discusión, y hay quienes lo ubican antes del cristianismo.\n\n"
   "Si te gustaría llegar a Santiago, está en el recorrido de nuestro Norte de España: escribinos y te contamos más.",
   NORTE + ["#caminodesantiago", "#santiagodecompostela"], insignia="Lo que nadie te cuenta")

pieza("pov", "2027-01-09-carrusel-pov", "2027-01-09", "13:00", "POV: tu primer viaje en grupo", [
    portada("avion_b", "POV: tu primer viaje en grupo", "", "Deslizá 👉", tam=112),
    top(None, 1, "Antes", "La valija lista", "Y cerró a la primera (casi)"),
    top(None, 2, "En el aeropuerto", "Caras nuevas", "Que en dos días van a ser amigas"),
    top("avion", 3, "El vuelo", "Ventanilla", "Y charla con la de al lado"),
    top(None, 4, "La llegada", "Nadie llega sola", "Alguien te está esperando"),
    top(None, 5, "La primera cena", "Ya somos grupo", "Brindis incluido"),
    top(None, 6, "La vuelta", "Un WhatsApp", "Que no se calla más"),
    cierre("¿Cómo fue tu primer viaje en grupo?", "Contanos en los comentarios.<br>Y si todavía no lo hiciste, este es tu año."),
], ["vista desde la ventanilla de un avión (portada)", "alguien cerrando una valija", "aeropuerto con gente",
    "ventanilla de avión con nubes", "llegada a un hotel o a un aeropuerto, abrazo o saludo",
    "grupo de amigas brindando en una cena", "amigas mirando el celular y riéndose"],
   "POV: tu primer viaje en grupo ✈️\n\n"
   "Llegás sin conocer a nadie y volvés con un grupo de WhatsApp que no para. Así es, casi siempre. Deslizá 👉\n\n"
   "1️⃣ La valija lista (y cerró a la primera, casi).\n"
   "2️⃣ En el aeropuerto: caras nuevas que en dos días van a ser amigas.\n"
   "3️⃣ El vuelo: ventanilla y charla con la de al lado.\n"
   "4️⃣ La llegada: nadie llega sola, alguien te está esperando.\n"
   "5️⃣ La primera cena: ya somos grupo, brindis incluido.\n"
   "6️⃣ La vuelta: un WhatsApp que no se calla más.\n\n"
   "¿Te pasó algo así? Contanos en los comentarios cómo fue tu primer viaje en grupo, o etiquetá a tu compañera de "
   "viaje.", BASE + ["#viajarsola", "#viajeengrupo", "#pov"], insignia="Viajar en grupo")

pieza("beatles1957", "2027-01-11-carrusel-1957", "2027-01-11", "19:00", "El día que empezó todo", [
    portada("estatua", "El día que John conoció a Paul", "1957 · 70 años · 2027", tam=110),
    top(None, "", "6 de julio de 1957", "Woolton", "Kermés de la iglesia de St Peter, Liverpool", "1957", ""),
    top(None, 1, "Los Quarrymen", "John, 16 años", "Tocaba con su banda de skiffle"),
    top(None, 2, "Un amigo en común", "Ivan Vaughan", "Los presentó ese mismo día"),
    top(None, 3, "Semanas después", "Paul, 15 años", "Lo invitaron a sumarse a la banda"),
    top("mathew-noche", "", "En 2027", "70 años", "Y lo celebramos en Liverpool", "70", "años"),
    cierre("¿Venís a Liverpool?", "The Beatle Experience:<br>del 25 de agosto al 4 de septiembre de 2027.",
           "History.com; National Museums Liverpool."),
], ["Liverpool, el puerto o el río Mersey (portada)", "una iglesia inglesa de barrio o una kermés",
    "alguien tocando una guitarra acústica", "dos amigos charlando", "una banda ensayando o un amplificador vintage",
    "Liverpool de noche o una calle con luces"],
   "El 6 de julio de 1957, en una kermés de iglesia en Woolton, Liverpool, un chico de 15 años fue a escuchar a una "
   "banda de skiffle. El cantante tenía 16. Se llamaban Paul y John 🎸\n\nDeslizá 👉\n\n"
   "📍 Kermés de la iglesia de St Peter, en Woolton.\n"
   "1️⃣ John, de 16 años, tocaba con su banda, los Quarrymen.\n"
   "2️⃣ Ivan Vaughan, un amigo en común, los presentó ese mismo día.\n"
   "3️⃣ Semanas después, invitaron a Paul a sumarse a la banda.\n\n"
   "En 2027 se cumplen 70 años de ese encuentro, y lo vamos a celebrar en Liverpool con The Beatle Experience, de la "
   "mano de Alejandra Peñalva y Myrna Cappiello. Del 25 de agosto al 4 de septiembre de 2027. Escribinos y te "
   "mandamos el itinerario.", BEATLES + ["#beatlesexperience", "#johnlennon", "#paulmccartney"], programa="beatles",
   insignia="The Beatle Experience")

pieza("feriados", "2027-01-14-carrusel-feriados", "2027-01-14", "19:00", "Los findes largos de 2027", [
    portada("avion", "Los findes largos de 2027", "Los que ya son seguros", "Guardalo y empezá a planear", tam=116),
    top(None, "", "Carnaval", "6 al 9 de febrero", "De sábado a martes", "4", "días"),
    top(None, "", "Semana Santa", "24 al 28 de marzo", "De miércoles a domingo*", "5", "días"),
    top(None, "", "Malvinas", "2 al 4 de abril", "De viernes a domingo", "3", "días"),
    top(None, "", "Independencia", "9 al 11 de julio", "De viernes a domingo", "3", "días"),
    cierre("¿A dónde te escapás?", "*El jueves 25 de marzo es no laborable:<br>depende de tu trabajo.<br><br>"
           "Los feriados trasladables y los puentes<br>de 2027 todavía no están confirmados.",
           "Ley 27.399 de feriados nacionales (feriados inamovibles)."),
], ["un calendario o una agenda, o una valija (portada)", "comparsa o carnaval, por ejemplo en Brasil",
    "ruta o viaje en auto por la montaña", "playa o lago tranquilo", "nieve o montaña en invierno"],
   "Los fines de semana largos de 2027 que ya son seguros 🗓️\n\n"
   "Son los que caen con feriados inamovibles, así que ya podés empezar a planear. Deslizá y guardalo 👉\n\n"
   "🎭 Carnaval: del sábado 6 al martes 9 de febrero (4 días).\n"
   "⛪ Semana Santa: del miércoles 24 al domingo 28 de marzo. El jueves 25 es no laborable, así que depende de tu "
   "trabajo: pueden ser 5 días.\n"
   "🇦🇷 Malvinas: del viernes 2 al domingo 4 de abril (3 días).\n"
   "🇦🇷 Independencia: del viernes 9 al domingo 11 de julio (3 días).\n\n"
   "Los feriados trasladables y los días no laborables con fines turísticos de 2027 todavía no están confirmados: "
   "cuando salgan, te contamos.\n\n¿A dónde te escapás en el primero? Contanos en los comentarios.",
   BASE + ["#feriados2027", "#findelargo", "#escapadas"], insignia="Calendario 2027",
   nota="Fechas calculadas de la Ley 27.399 (feriados inamovibles) y del calendario 2027 (Pascua 28/3). No se pudieron "
   "leer argentina.gob.ar ni la prensa (la red de la sesión no los deja). Antes de publicar, si se puede, "
   "confirmarlo en argentina.gob.ar.")

pieza("beatles", "2027-01-18-carrusel-beatles-lugares", "2027-01-18", "19:00", "Los 5 lugares de los Beatles", [
    portada("mathew-noche", "Los 5 lugares de los Beatles en Liverpool", tam=104),
    top("cavern-luces", 1, "Mathew Street", "Cavern Club", "Tocaron ahí unas 292 veces"),
    top("pennylane", 2, "La canción de Paul", "Penny Lane", "Una calle real de su infancia"),
    top("strawberry", 3, "La canción de John", "Strawberry Field", "Un hogar de niños cerca de su casa", tam=100),
    top(None, 4, "Woolton", "St Peter", "Donde John conoció a Paul en 1957"),
    top("estatua", 5, "Pier Head", "Los cuatro", "La estatua junto al río Mersey"),
    cierre("¿Cuál visitarías primero?", "Los recorremos en The Beatle Experience,<br>del 25 de agosto al 4 de septiembre de 2027.",
           "National Museums Liverpool; History.com; prensa sobre el Cavern Club (las cifras varían)."),
], ["Liverpool de noche o Mathew Street (portada)", "un club de música en un sótano, luces y ladrillo",
    "una calle de barrio inglés con casas bajas", "un portón rojo o un parque inglés",
    "una iglesia inglesa de barrio", "el río Mersey o el puerto de Liverpool"],
   "Cinco lugares de Liverpool que cualquier fan de los Beatles tiene que conocer 🎸\n\nDeslizá 👉\n\n"
   "1️⃣ Cavern Club: entre 1961 y 1963 los Beatles tocaron ahí cerca de 300 veces (la cifra más citada es 292). "
   "El club original cerró en 1973 y se reconstruyó en 1984, casi en el mismo lugar.\n"
   "2️⃣ Penny Lane: una calle real de Liverpool que Paul recordaba de chico.\n"
   "3️⃣ Strawberry Field: un hogar de niños del Ejército de Salvación, cerca de la casa de John en Woolton. Las dos "
   "canciones salieron juntas en febrero de 1967.\n"
   "4️⃣ St Peter, en Woolton: la iglesia donde John y Paul se conocieron en 1957.\n"
   "5️⃣ La estatua de los cuatro, en el Pier Head, junto al río Mersey.\n\n"
   "Los vamos a recorrer en The Beatle Experience, del 25 de agosto al 4 de septiembre de 2027, con Alejandra "
   "Peñalva y Myrna Cappiello. Escribinos y te mandamos el itinerario.",
   BEATLES + ["#beatlesexperience", "#cavernclub", "#pennylane"], programa="beatles",
   insignia="The Beatle Experience", reemplaza=["2027-01-18-carrusel-pennylane",
                                                                              "2027-01-27-carrusel-cavern"])

pieza("sidra", "2027-01-20-carrusel-sidra", "2027-01-20", "19:00", "¿Por qué tan alto?", [
    portada("covadonga_b", "¿Por qué la sidra se sirve tan alto?", tam=108),
    top(None, 1, "Se escancia", "Desde lo alto", "Para que golpee contra el borde del vaso"),
    top(None, 2, "El golpe importa", "Espuma", "Libera el gas por unos segundos"),
    top(None, 3, "Un culín", "Poquito", "Y se toma enseguida"),
    top("covadonga", 4, "Asturias", "Covadonga", "Una de las seis regiones de nuestro Norte"),
    cierre("¿Brindamos juntas?", "Lo vivimos en nuestro<br>Norte de España 2027.",
           "Turismo de Asturias; Maldita.es; eldiario.es."),
], ["paisaje verde de Asturias (portada)", "alguien escanciando sidra, sirviéndola desde arriba",
    "sidra o cerveza con espuma en un vaso, en cámara lenta", "brindis con vasos", "Picos de Europa o lagos de montaña"],
   "Si alguna vez viste a alguien servir sidra con el brazo bien arriba, no es para lucirse 😄\n\nDeslizá 👉\n\n"
   "1️⃣ En Asturias la sidra se escancia: se tira desde lo alto para que golpee contra el borde del vaso.\n"
   "2️⃣ Ese golpe libera el gas y la vuelve espumosa por unos segundos.\n"
   "3️⃣ Por eso se sirve poquito, un culín, y se toma enseguida.\n\n"
   "Lo vas a vivir en nuestro Norte de España 2027. Escribinos y te contamos el recorrido.",
   NORTE + ["#asturias", "#sidra"], programa="espana", insignia="Lo que nadie te cuenta")

pieza("checklist", "2027-01-22-carrusel-checklist", "2027-01-22", "19:00", "Checklist antes de viajar", [
    portada("pasaporte_osc", "Checklist antes de viajar", "Guardalo para tu próximo viaje", "Deslizá 👉", tam=116),
    top("pasaporte", 1, "Si vas a Europa", "Tu pasaporte", "Vigente 3 meses después de la vuelta", "10",
        "años de emitido<br>como máximo"),
    top(None, 2, "Por las dudas", "Sacale una foto", "Y guardala en tu mail"),
    top(None, 3, "Antes de salir", "Avisá a tu banco", "Para que no te bloqueen la tarjeta"),
    top(None, 4, "Para la valija", "Un candado chico", "Y para el locker del hotel"),
    top(None, 5, "En España", "Un adaptador", "El enchufe es distinto al nuestro"),
    cierre("¿Qué más agregarías?", "Contanos en los comentarios<br>y guardá este posteo.",
           "Reglamento (UE) 2016/399, art. 6 (Código de fronteras Schengen); Your Europe."),
], ["alguien guardando un pasaporte en la valija (portada)", "un pasaporte abierto", "foto con el celular a un documento",
    "pago con tarjeta o un cajero", "un candado en una valija", "un enchufe o un cargador"],
   "Antes de viajar, revisá esta lista ✅ Guardala para tu próximo viaje.\n\n"
   "1️⃣ Tu pasaporte: para el espacio Schengen tiene que seguir vigente al menos tres meses después del día en que "
   "salís de Europa, y tiene que haber sido emitido en los últimos diez años. Si volvés el 10 de junio, tiene que "
   "vencer después del 10 de septiembre.\n"
   "2️⃣ Sacale una foto y guardala en tu mail: si lo perdés, ayuda mucho.\n"
   "3️⃣ Avisá a tu banco que viajás, para que no te bloqueen la tarjeta.\n"
   "4️⃣ Un candado chico, para la valija y para el locker del hotel.\n"
   "5️⃣ Un adaptador: en España el enchufe es distinto al nuestro.\n\n"
   "¿Qué más agregarías? Contanos en los comentarios. Y si tenés dudas con tu pasaporte, escribinos y lo revisamos "
   "juntas.", BASE + ["#tipsdeviaje", "#viajaraeuropa", "#pasaporte"],
   "Regla del pasaporte verificada el 22/12/2026: Reglamento (UE) 2016/399, art. 6, y Your Europe (europa.eu).",
   reemplaza=["2027-01-22-carrusel-pasaporte"], tipo="educativo")

pieza("bilbao", "2027-01-25-carrusel-guggenheim", "2027-01-25", "19:00", "El efecto Bilbao", [
    portada("bilbao", "¿Un museo puede cambiar una ciudad?", tam=108),
    top(None, "", "18 de octubre de 1997", "Guggenheim", "Abre a orillas de la ría de Bilbao", "1997", ""),
    top(None, 1, "El arquitecto", "Frank Gehry", "Diseñó sus formas curvas"),
    top(None, 2, "Su piel", "Titanio", "Piedra y vidrio que cambian con la luz"),
    top(None, 3, "En todo el mundo", "Efecto Bilbao", "El cambio que el museo trajo a la ciudad"),
    cierre("¿Lo conocemos juntas?", "Está en nuestro<br>Norte de España 2027.", "Museo Guggenheim Bilbao."),
], ["el Museo Guggenheim de Bilbao (portada)", "la ría de Bilbao", "un edificio de formas curvas o la fachada del museo",
    "reflejos de luz en metal o titanio", "Bilbao, calles o vista de la ciudad"],
   "¿Un museo puede cambiar una ciudad entera? En Bilbao, sí ✨\n\nDeslizá 👉\n\n"
   "📍 El Museo Guggenheim abrió el 18 de octubre de 1997, a orillas de la ría.\n"
   "1️⃣ Lo diseñó Frank Gehry.\n"
   "2️⃣ Su fachada de titanio, piedra y vidrio parece moverse con la luz.\n"
   "3️⃣ Fue tan importante para la ciudad que en todo el mundo se habla del \"efecto Bilbao\".\n\n"
   "Lo visitamos en nuestro Norte de España 2027. Escribinos y te contamos el recorrido completo.",
   NORTE + ["#bilbao", "#guggenheim", "#paisvasco"], programa="espana", insignia="Lo que nadie te cuenta")

pieza("duelo", "2027-01-27-carrusel-esteoeste", "2027-01-27", "19:00", "¿Este o este?", [
    portada("gaztelugatxe_b", "¿Este o este?", "Edición Norte de España", "Votá en los comentarios", tam=130),
    top("bilbao", "", "Duelo 1 · A", "Bilbao", "Museos y ría"),
    top("concha", "", "Duelo 1 · B", "San Sebastián", "La playa de La Concha"),
    top(None, "", "Duelo 2 · A", "Sidra", "Asturias"),
    top("rioja", "", "Duelo 2 · B", "Vino", "La Rioja"),
    top("covadonga", "", "Duelo 3 · A", "Montaña", "Picos de Europa"),
    top("gaztelugatxe", "", "Duelo 3 · B", "Mar", "La costa vasca"),
    cierre("¿Cuáles elegiste?", "Comentá tus tres respuestas,<br>por ejemplo: A, B, A."),
], ["San Juan de Gaztelugatxe o la costa vasca (portada)", "Bilbao", "San Sebastián, la playa de La Concha",
    "sidra servida en Asturias", "copa de vino en un viñedo", "Picos de Europa", "acantilados o mar Cantábrico"],
   "¿Este o este? Edición Norte de España 🤔\n\nTres duelos, una sola elección por cada uno. Deslizá 👉\n\n"
   "1️⃣ Bilbao o San Sebastián\n2️⃣ Sidra asturiana o vino de La Rioja\n3️⃣ Montaña o mar\n\n"
   "Comentá tus tres respuestas (por ejemplo: A, B, A) y contanos por qué. Nosotras ya sabemos las nuestras 😉\n\n"
   "Si el Norte de España te tienta, escribinos y te contamos nuestro viaje de mayo.",
   NORTE + ["#esteoeste", "#sansebastian"], programa="espana", insignia="Votá")


def foto_uri(clave):
    return (RAIZ / FOTOS[clave]["archivo"]).as_uri() if clave else None


def credito_foto(clave):
    f = FOTOS[clave]
    return f"{f['autor']} ({f['licencia']})"


def datos(d, medios=None):
    """Datos para la plantilla. medios: lista de textos de créditos (para el cierre)."""
    d = dict(d)
    if d.get("_cierre"):
        cred = []
        if d["_fuentes"]:
            cred.append("<b>Fuentes</b><br>" + d["_fuentes"])
        if medios:
            cred.append(medios)
        d["creditos"] = cred
    if "foto" in d:
        d["foto"] = foto_uri(d["foto"])
    return {k: v for k, v in d.items() if not k.startswith("_") and v is not None}


def texto_medios(videos, fotos):
    partes = []
    if videos:
        partes.append("<b>Videos</b><br>Pexels.")
    if fotos:
        partes.append("<b>Fotos</b><br>" + "; ".join(dict.fromkeys(credito_foto(c) for c in fotos)) + ". Vía Wikimedia Commons.")
    return "<br>".join(partes)


def caption(p, videos, fotos):
    pie = ("Videos de Pexels y fotos con licencia" if videos and fotos else "Videos de Pexels" if videos
           else "Fotos con licencia") + "; créditos y fuentes en la última lámina."
    return p["texto"] + "\n\n" + CONTACTO + "\n\n" + pie


def fotos_de(p):
    vistos = []
    for d in p["laminas"]:
        if d.get("foto") and d["foto"] not in vistos:
            vistos.append(d["foto"])
    return vistos


def render(claves):
    for c in claves:
        p = PIEZAS[c]
        carpeta = MES / "piezas" / p["id"]
        carpeta.mkdir(parents=True, exist_ok=True)
        for viejo in carpeta.glob("*.png"):
            viejo.unlink()
        medios = texto_medios(False, fotos_de(p))
        for i, d in enumerate(p["laminas"], 1):
            render_png(d["_plantilla"], datos(d, medios), carpeta / f"{i:02d}-lamina.png")
        print("render", p["id"], flush=True)


def paneo(foto, salida):
    fc = ("scale=1400:1750:force_original_aspect_ratio=increase,"
          f"crop=1080:1350:x='(iw-1080)*t/{DUR}':y='(ih-1350)/2',fps=30,setsar=1")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", str(foto), "-vf", fc, "-t", str(DUR),
                    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", str(salida)], check=True)


def montar(video, capa, salida):
    fc = ("[0]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,fps=30,setsar=1[bg];"
          "[bg][1]overlay=0:0,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", str(video), "-i", str(capa),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc,
                    "-map", "[v]", "-map", "2", "-t", str(DUR), "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-movflags", "+faststart", str(salida)], check=True)


def a_jpg(png, jpg):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-q:v", "2", str(jpg)], check=True)


def videos(carpeta, claves):
    for c in claves:
        p = PIEZAS[c]
        destino = RAIZ / "publicar" / p["id"]
        destino.mkdir(parents=True, exist_ok=True)
        for viejo in destino.glob("*"):
            viejo.unlink()
        con_video, fotos, faltan = False, [], []
        with tempfile.TemporaryDirectory() as tmp:
            tmp = Path(tmp)
            for i, d in enumerate(p["laminas"][:-1], 1):
                encontrados = sorted(carpeta.glob(f"{c}-{i:02d}.*")) if carpeta else []
                capa = tmp / f"capa{i}.png"
                render_png(d["_plantilla"], {**datos(d), "capa": True}, capa, transparente=True)
                if encontrados:
                    montar(encontrados[0], capa, destino / f"{i:02d}.mp4")
                    con_video = True
                elif d.get("foto"):
                    fondo = tmp / f"paneo{i}.mp4"
                    paneo(RAIZ / FOTOS[d["foto"]]["archivo"], fondo)
                    montar(fondo, capa, destino / f"{i:02d}.mp4")
                    fotos.append(d["foto"]) if d["foto"] not in fotos else None
                    faltan.append(i)
                else:
                    png = tmp / f"l{i}.png"
                    render_png(d["_plantilla"], datos(d), png)
                    a_jpg(png, destino / f"{i:02d}.jpg")
                    faltan.append(i)
            n = len(p["laminas"])
            png = tmp / "cierre.png"
            render_png("lamina_foto", datos(p["laminas"][-1], texto_medios(con_video, fotos)), png)
            a_jpg(png, destino / f"{n:02d}.jpg")
        (destino / "caption.txt").write_text(caption(p, con_video, fotos) + "\n\n" + " ".join(p["hashtags"]),
                                             encoding="utf-8")
        print(p["id"], "sin video:", faltan or "ninguna", flush=True)


def lista():
    for c, p in PIEZAS.items():
        print(f"\n{p['fecha'][8:10]}/01 · {p['titulo']}")
        for i, b in enumerate(p["busca"], 1):
            print(f"  {c}-{i:02d}: {b}")


if __name__ == "__main__":
    orden, *resto = sys.argv[1:] or ["render"]
    if orden == "render":
        render(resto or list(PIEZAS))
    elif orden == "videos":
        carpeta = Path(resto[0]) if resto and resto[0] != "-" else None
        videos(carpeta, resto[1:] or list(PIEZAS))
    elif orden == "lista":
        lista()
