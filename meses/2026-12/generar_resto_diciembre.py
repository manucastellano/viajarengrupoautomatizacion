"""Contenido nuevo de Instagram del 12 al 31 de diciembre 2026, con fotos libres de Wikimedia Commons.

Uso: .venv/bin/python meses/2026-12/generar_resto_diciembre.py
Las fotos están en material/stock/2026-12/ (no se versionan); autores y licencias en meses/2026-12/fuentes-nuevas.json.
Ninguna pieza lleva precio ni cupos: el precio del Norte se verificó el 21/10 (más de 15 días).
Los ids terminan en "-n" para no pisar las piezas que ya están en el tablero.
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

HOY = date(2026, 12, 10)
MES = RAIZ / "meses" / "2026-12"
STOCK = RAIZ / "material" / "stock" / "2026-12"
FUENTES = json.loads((MES / "fuentes-nuevas.json").read_text(encoding="utf-8"))
HT = ["#viajarengrupo", "#viajesgrupales", "#agenciadeviajes"]
NOTA = "\n\n———\nNota de producción (no copiar en Instagram):\n"
CONTACTO = "📲 El WhatsApp de Bettina está en el link de nuestro perfil."
D = date

piezas: list[Pieza] = []
renders: dict[str, list[tuple[str, dict]]] = {}
fotos_de: dict[str, list[str]] = {}


def f(nombre: str) -> Path:
    return STOCK / f"{nombre}.jpg"


def credito(nombres: list[str]) -> str:
    vistos = []
    for n in nombres:
        c = FUENTES[n]
        linea = f"{c['autor']} ({c['licencia']})"
        if linea not in vistos:
            vistos.append(linea)
    return "Fotos: " + "; ".join(vistos) + ", vía Wikimedia Commons." if len(vistos) > 1 else \
        "Foto: " + vistos[0] + ", vía Wikimedia Commons."


def pieza(p: Pieza, laminas, fotos):
    piezas.append(p)
    renders[p.id] = laminas
    fotos_de[p.id] = fotos


def carrusel(fecha, pilar, tema, titulo, texto, hashtags, portada, laminas, cierre, nota=""):
    sl = [("lamina", {"titulo": titulo, "etiqueta": portada[0], "foto": f(portada[1]) if portada[1] else None,
                          "posicion": portada[2] if len(portada) > 2 else None})]
    usadas = [portada[1]] if portada[1] else []
    for i, (t, x, foto) in enumerate(laminas, 1):
        sl.append(("lamina", {"numero": i, "titulo": t, "texto": x, "foto": f(foto) if foto else None,
                              "oscuro": False, "posicion": "abajo" if foto else None}))
        if foto:
            usadas.append(foto)
    sl.append(("lamina", {"titulo": cierre[0], "etiqueta": "Escribinos", "texto": cierre[1], "oscuro": True}))
    pieza(Pieza(id=f"{fecha.isoformat()}-carrusel-n", fecha=fecha, hora="19:00", formato="carrusel", pilar=pilar,
                tema=tema, titulo=titulo, texto=texto + (NOTA + nota if nota else ""), hashtags=HT + hashtags), sl, usadas)


def post(fecha, pilar, tema, titulo, texto, hashtags, lamina, foto, hora="13:00", nota=""):
    lamina = dict(lamina, foto=f(foto))
    pieza(Pieza(id=f"{fecha.isoformat()}-post-n", fecha=fecha, hora=hora, formato="post", pilar=pilar, tema=tema,
                titulo=titulo, texto=texto + (NOTA + nota if nota else ""), hashtags=HT + hashtags), [("lamina", lamina)], [foto])


def historias(fecha, tema, titulo, placas, linea, nota):
    sl, usadas = [], []
    for datos in placas:
        if datos.get("foto"):
            usadas.append(datos["foto"])
            datos = dict(datos, foto=f(datos["foto"]))
        sl.append(("historia", datos))
    pieza(Pieza(id=f"{fecha.isoformat()}-historias-n", fecha=fecha, hora="10:00", formato="historias", pilar="agencia",
                tema=tema, titulo=titulo, texto=linea + NOTA + nota), sl, usadas)


# ============================== 12 al 31 de diciembre ==============================
post(D(2026, 12, 12), "destino", "Santiago de Compostela", "Santiago: la emoción de llegar",
     "Hay plazas que se sienten antes de verlas ✨\n\n"
     "Llegar al Obradoiro y quedarse un rato mirando la Catedral de Santiago es de esos momentos que no se explican: "
     "peregrinos que terminan el Camino, abrazos, silencio y piedra.\n\n"
     "Santiago es la primera base de nuestro viaje Norte de España con los 5 sentidos (24 de mayo al 10 de junio de 2027): "
     "tres noches para recorrer el casco histórico, el Mercado de Abastos y probar el pulpo a feira, sin correr.\n\n"
     "¿Ya estuviste en Santiago o lo tenés pendiente? Dejanos tu comentario.",
     ["#santiagodecompostela", "#galicia", "#nortedeespaña"],
     {"titulo": "Santiago de Compostela", "etiqueta": "Norte de España 2027", "posicion": "abajo"}, "santiago")

carrusel(D(2026, 12, 14), "destino", "Norte de España en 5 paradas", "Norte de España, 5 paradas",
         "Un norte para descubrir con tiempo 🌿\n\n"
         "Del Atlántico a La Rioja: cinco bases de tres noches, para dormir sin hacer y deshacer la valija todos los días. "
         "Deslizá y conocé las paradas de nuestro viaje Norte de España con los 5 sentidos.\n\n"
         "Viajamos del 24 de mayo al 10 de junio de 2027, acompañados por Bettina, de Viajar en Grupo, y Eugenia, de Concepto Viajes Grupales.\n\n"
         "Si querés el itinerario completo, escribinos y te lo mandamos.",
         ["#nortedeespaña", "#españa", "#sansebastian", "#larioja"],
         ("La España verde", "covadonga_b"),
         [("Santiago", "La Catedral, el casco histórico y el Mercado de Abastos.", "santiago"),
          ("Gijón", "Base para Oviedo, Llanes y la Playa de las Catedrales.", None),
          ("Bilbao", "El Guggenheim, las Siete Calles y los pintxos.", "bilbao"),
          ("San Sebastián", "La Concha, el Mercado de la Bretxa y la costa vasca.", "concha"),
          ("Logroño", "Bodegas, Laguardia y una Noche de Blanco entre viñedos.", "rioja")],
         ("¿Te sumás al Norte?", "Escribinos y te mandamos el itinerario completo."),
         nota="Fotos libres de Wikimedia Commons (créditos al pie del texto). La lámina de Gijón va sin foto: no hay una libre "
              "de Gijón en la selección. La portada es un paisaje de Asturias (Picos de Europa), sin nombrarlo, porque el itinerario no los visita.")

historias(D(2026, 12, 15), "tip", "Tip: mirá tu pasaporte",
          [{"etiqueta": "Tip de viaje", "titulo": "Mirá tu pasaporte hoy",
            "texto": "Fijate cuándo vence antes de reservar tu viaje de 2027.", "foto": "pasaporte", "top": 170}],
          "Tip: revisar el vencimiento del pasaporte.",
          "Subir tal cual. La foto es de un pasaporte ficticio (dominio público). No se da ninguna regla de vigencia: cada país pide la suya.")

post(D(2026, 12, 18), "destino", "The Beatle Experience", "No solo la Beatleweek",
     "No es un viaje más a la Beatleweek 🎸\n\n"
     "Muchos viajan a Liverpool para ver los conciertos. Nosotros te proponemos vivir The Beatle Experience: "
     "Londres y Liverpool desde otra mirada, con una guía especializada que conoce cada historia, encuentros únicos y noches distintas, "
     "lejos de la programación de siempre.\n\n"
     "Y lo vivimos con Alejandra Peñalva y Myrna Cappiello, las hermanas más fanáticas de los Beatles. "
     "Del 25 de agosto al 4 de septiembre de 2027.\n\n"
     "Si sos fan, o si querés conocer Liverpool con quienes más la disfrutan, escribinos y te mandamos el itinerario.",
     ["#thebeatles", "#liverpool", "#beatleweek", "#cavernclub"],
     {"titulo": "The Beatle Experience", "etiqueta": "No solo la Beatleweek", "posicion": "abajo"}, "mathew-noche", hora="19:00",
     nota="Confirmar con Alejandra y Myrna que están de acuerdo con \"las hermanas más fanáticas de los Beatles\".")

historias(D(2026, 12, 20), "encuesta", "¿Norte de España o Liverpool?",
          [{"etiqueta": "Tu 2027", "titulo": "¿Norte de España o Liverpool?", "texto": "Votá en la encuesta 👇",
            "foto": "concha", "posicion": "abajo"}],
          "Encuesta: ¿Norte de España o Liverpool?",
          "Bettina la sube desde el celular y agrega el sticker de encuesta con dos opciones: \"Norte de España\" y \"Liverpool\". "
          "La API no pone stickers, así que esta historia no se puede programar en Buffer con la encuesta.")

carrusel(D(2026, 12, 21), "agencia", "Tu 2027 viajando en grupo", "Tu 2027, en grupo",
         "Si 2027 es el año de ese viaje, que sea acompañado ✈️\n\n"
         "Estas son las dos salidas que estamos armando con más cariño para el año que viene. Deslizá y elegí la tuya.\n\n"
         "En las dos viajás con un grupo chico, con acompañamiento de principio a fin y con tiempo para disfrutar, sin correr.\n\n"
         "¿Querés que te mandemos el itinerario de alguna? Escribinos.",
         ["#viajes2027", "#nortedeespaña", "#liverpool", "#viajarenamigas"],
         ("2027", "avion_b"),
         [("Norte de España", "Del 24 de mayo al 10 de junio. Cinco bases, cuatro bodegas y mucho sabor.", "concha"),
          ("The Beatle Experience", "Del 25 de agosto al 4 de septiembre. Londres y Liverpool, con Alejandra y Myrna.", "cavern-luces")],
         ("¿Cuál es la tuya?", "Escribinos y te mandamos el itinerario."),
         nota="Sin precios a propósito: ninguno está verificado en los últimos 15 días. \"Grupo chico\": confirmar que vale para las dos salidas.")

post(D(2026, 12, 24), "agencia", "Felices fiestas", "Felices fiestas",
     "Gracias por viajar con nosotros este año 🎄\n\n"
     "Cada salida fue distinta, pero todas tuvieron algo en común: gente que llegó sin conocerse y volvió con amigos. "
     "Eso es lo que más nos gusta de viajar en grupo.\n\n"
     "Les deseamos una Nochebuena y una Navidad muy lindas, con la mesa llena y los que quieren cerca.\n\n"
     "Dejanos tu comentario: ¿qué viaje te gustaría regalarte en 2027?",
     ["#felicesfiestas", "#navidad", "#viajarenamigas"],
     {"titulo": "Felices fiestas", "etiqueta": "Viajar en Grupo", "posicion": "abajo"}, "navidad", hora="10:00",
     nota="La foto es el mercado navideño de Salzburgo (Austria), que no es destino nuestro: no nombrar el lugar. "
          "Ya hay historias de Felices fiestas ese día: elegir si van las dos o solo una.")

historias(D(2026, 12, 26), "dato", "Dato del Norte: Bilbao",
          [{"etiqueta": "Dato del Norte", "titulo": "Bilbao cambió con un museo",
            "texto": "El Guggenheim abrió en 1997 y transformó la ría.", "foto": "bilbao", "posicion": "abajo"}],
          "Dato: el Guggenheim de Bilbao.",
          "Subir tal cual. Opcional: agregar un sticker de enlace al carrusel del 14 (lo hace Bettina desde el celular).")

carrusel(D(2026, 12, 28), "educativo", "Checklist para tu viaje 2027", "Checklist viajero 2027",
         "Antes de reservar, hacé esta lista 📝\n\n"
         "Cinco cosas simples que te ahorran sustos en cualquier viaje al exterior. Ninguna lleva más de un rato, y hacerlas con tiempo te deja disfrutar la previa con tranquilidad. Guardá el carrusel para tenerlo a mano.\n\n"
         "Si tenés dudas con alguna, escribinos y te ayudamos.",
         ["#tipsdeviaje", "#viajes2027", "#viajarenamigas"],
         ("Antes de reservar", "pasaporte", "abajo"),
         [("Pasaporte", "Fijate la fecha de vencimiento hoy, no la semana del viaje.", None),
          ("Seguro de viaje", "Que cubra salud y equipaje durante todo el viaje.", None),
          ("Tu banco", "Avisá que viajás y consultá cómo usar tus tarjetas afuera.", None),
          ("Copias digitales", "Pasaporte, pasajes y seguro, guardados en el celular y en un mail.", None),
          ("Valija liviana", "Menos cosas, más espacio para lo que traigas de vuelta.", None)],
         ("¿Tenés dudas?", "Escribinos y te ayudamos a prepararte."),
         nota="Consejos generales: no se dan reglas de vigencia ni requisitos de ningún país.")

post(D(2026, 12, 31), "agencia", "Feliz 2027", "Feliz 2027",
     "Que 2027 venga con muchos despegues 🥂\n\n"
     "Cerramos el año agradecidos por cada persona que eligió viajar con nosotros y por las que ya se están preparando para lo que viene: "
     "el Norte de España en mayo y The Beatle Experience en agosto.\n\n"
     "Que el año nuevo te encuentre con la valija lista y buena compañía.\n\n"
     "Dejanos tu comentario: ¿a dónde te gustaría viajar en 2027?",
     ["#feliz2027", "#añonuevo", "#viajes2027"],
     {"titulo": "Feliz 2027", "etiqueta": "Viajar en Grupo", "posicion": "abajo"}, "avion", hora="12:00")

# ============================== texto final, revisión y render ==============================
for p in piezas:
    if p.formato == "historias":
        continue
    cuerpo, sep, resto = p.texto.partition(NOTA)
    p.texto = cuerpo.rstrip() + "\n\n" + CONTACTO + "\n\n" + credito(fotos_de[p.id]) + (sep + resto if sep else "")

for pid, laminas in renders.items():
    for _, datos in laminas:
        if datos.get("foto") is not None and not Path(datos["foto"]).exists():
            raise SystemExit(f"Falta la foto de {pid}: {datos['foto']}")
problemas = {p.id: v for p in piezas if (v := revisar(p, None, HOY))}
for p in piezas:
    if p.formato != "historias":
        n = len(p.texto.partition(NOTA)[0])
        if not 400 <= n <= 1200:
            problemas.setdefault(p.id, []).append(f"Texto de {n} caracteres (400 a 1200)")
if problemas:
    print(json.dumps(problemas, ensure_ascii=False, indent=2))
    raise SystemExit("Hay piezas con problemas: no se renderiza nada.")

(MES / "piezas-nuevas.json").write_text(json.dumps([p.__dict__ | {"fecha": p.fecha.isoformat()} for p in piezas],
                                                    ensure_ascii=False, indent=2, default=str), encoding="utf-8")
for pid, laminas in renders.items():
    for i, (plantilla, datos) in enumerate(laminas, 1):
        render_png(plantilla, datos, MES / "piezas" / pid / f"{i:02d}-{plantilla}.png")
    print("render", pid, len(laminas), flush=True)
print("listo:", len(piezas), "piezas nuevas")
