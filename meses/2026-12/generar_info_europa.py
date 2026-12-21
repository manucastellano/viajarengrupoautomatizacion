"""Piezas informativas sobre los nuevos controles para entrar a Europa (EES y ETIAS), pedidas por Manuel el 21/12.

Uso: .venv/bin/python meses/2026-12/generar_info_europa.py
Datos verificados el 21/12/2026 en fuentes oficiales de la UE:
- EES: home-affairs.ec.europa.eu (empezó el 12/10/2025, plenamente operativo el 10/04/2026; 4 huellas y foto
  la primera vez; después, verificación rápida; menores de 12 no dejan huellas; se terminó el sello manual).
- ETIAS: home-affairs.ec.europa.eu (costará 20 €; exentos menores de 18 y mayores de 70),
  eeas.europa.eu (vale 3 años o hasta que venza el pasaporte; la fecha se anuncia con al menos 6 meses de aviso).
  No se da fecha de inicio: no hay una fecha oficial confirmada.
Fotos ya usadas en el mes (material/stock/2026-12/, créditos en fuentes-nuevas.json).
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

HOY = date(2026, 12, 21)
MES = RAIZ / "meses" / "2026-12"
STOCK = RAIZ / "material" / "stock" / "2026-12"
FUENTES = json.loads((MES / "fuentes-nuevas.json").read_text(encoding="utf-8"))
HT = ["#viajarengrupo", "#viajesgrupales", "#agenciadeviajes", "#viajaraeuropa", "#tipsdeviaje"]
NOTA = "\n\n———\nNota de producción (no copiar en Instagram):\n"
CONTACTO = "📲 El WhatsApp de Bettina está en el link de nuestro perfil."


def f(n):
    return STOCK / f"{n}.jpg"


def credito(n):
    c = FUENTES[n]
    return f"Foto: {c['autor']} ({c['licencia']}), vía Wikimedia Commons."


piezas, renders = [], {}

# ---------------- Carrusel EES ----------------
ees = Pieza(
    id="2026-12-27-carrusel-ees", fecha=date(2026, 12, 27), hora="19:00", formato="carrusel", pilar="agencia",
    tema="EES: nuevo control de entrada a Europa", titulo="Chau sello en Europa",
    texto=(
        "¿Viajás a Europa en 2027? Esto cambió 🛂\n\n"
        "Desde el 10 de abril de 2026 funciona en todas las fronteras del espacio Schengen el EES, el nuevo sistema "
        "de entradas y salidas de la Unión Europea. Ya no te sellan el pasaporte: la primera vez que entrás, "
        "registran tus huellas y una foto de tu cara.\n\n"
        "Deslizá y te contamos qué tenés que saber para llegar tranquila.\n\n"
        "Y si viajás con nosotros, no te preocupes: te acompañamos en cada paso, también en el aeropuerto.\n\n"
        "Guardá este posteo para tu próximo viaje.\n\n"
        + CONTACTO + "\n\n" + credito("pasaporte")
        + NOTA + "Datos verificados el 21/12/2026 en home-affairs.ec.europa.eu (Comisión Europea). "
        "La foto es un pasaporte ficticio (dominio público). Va antes del carrusel de ETIAS del 30/12."
    ),
    hashtags=HT + ["#ees", "#schengen"],
)
piezas.append(ees)
renders[ees.id] = [
    ("lamina", {"titulo": "Europa ya no sella tu pasaporte", "etiqueta": "Lo nuevo para viajar en 2027",
                "foto": f("pasaporte_osc"), "posicion": "abajo"}),
    ("lamina", {"numero": 1, "titulo": "Chau sello", "oscuro": False,
                "texto": "Desde el 10 de abril de 2026, tu entrada y salida de Europa queda registrada en un sistema digital: el EES."}),
    ("lamina", {"numero": 2, "titulo": "La primera vez", "oscuro": False,
                "texto": "En el control te escanean el pasaporte, te toman cuatro huellas y una foto de la cara."}),
    ("lamina", {"numero": 3, "titulo": "Las siguientes", "oscuro": False,
                "texto": "Ya quedás registrada: en los próximos viajes es solo una verificación rápida."}),
    ("lamina", {"numero": 4, "titulo": "¿Y los chicos?", "oscuro": False,
                "texto": "A los menores de 12 años no les toman las huellas."}),
    ("lamina", {"numero": 5, "titulo": "Nuestro consejo", "oscuro": False,
                "texto": "La primera vez puede llevar un poco más de tiempo: llegá con calma y con el pasaporte a mano."}),
    ("lamina", {"titulo": "¿Viajamos juntas?", "etiqueta": "Escribinos", "oscuro": True,
                "texto": "Te acompañamos de principio a fin, también en el aeropuerto."}),
]

# ---------------- Historia EES (adelanto) ----------------
hist = Pieza(
    id="2026-12-27-historias-ees", fecha=date(2026, 12, 27), hora="10:00", formato="historias", pilar="agencia",
    tema="EES: adelanto", titulo="¿Sabías que Europa ya no sella el pasaporte?",
    texto="Adelanto del carrusel del EES."
    + NOTA + "Subir tal cual. A la noche, si se quiere, Bettina puede compartir el carrusel desde el celular.",
)
piezas.append(hist)
renders[hist.id] = [
    ("historia", {"etiqueta": "¿Sabías que…?", "titulo": "Europa ya no sella tu pasaporte",
                  "texto": "Esta noche te contamos qué cambió 👀", "foto": f("pasaporte_osc"), "posicion": "abajo",
                  "credito": credito("pasaporte")}),
]

# ---------------- Carrusel ETIAS ----------------
etias = Pieza(
    id="2026-12-30-carrusel-etias", fecha=date(2026, 12, 30), hora="19:00", formato="carrusel", pilar="agencia",
    tema="ETIAS: el permiso que se viene", titulo="ETIAS: lo que se viene",
    texto=(
        "Seguro escuchaste hablar del ETIAS ✈️ Te contamos qué es, sin vueltas.\n\n"
        "Es una autorización de viaje que la Unión Europea les va a pedir a quienes, como los argentinos, hoy "
        "entran a Europa sin visa. Se va a tramitar online, antes de viajar.\n\n"
        "Lo importante: todavía no se pide. La UE va a anunciar la fecha de inicio con al menos seis meses de "
        "anticipación, y apenas se sepa te avisamos.\n\n"
        "Deslizá para ver cuánto va a costar, cuánto dura y quiénes no lo pagan.\n\n"
        + CONTACTO + "\n\n" + credito("avion_b")
        + NOTA + "Datos verificados el 21/12/2026 en home-affairs.ec.europa.eu y eeas.europa.eu. "
        "No poner fecha de inicio: no hay una oficial confirmada (medios hablan de 2027). Revisar el día antes de publicar "
        "que siga sin anunciarse."
    ),
    hashtags=HT + ["#etias", "#schengen"],
)
piezas.append(etias)
renders[etias.id] = [
    ("lamina", {"titulo": "ETIAS: lo que se viene", "etiqueta": "Viajar a Europa", "foto": f("avion_b"),
                "posicion": "abajo"}),
    ("lamina", {"numero": 1, "titulo": "Todavía no se pide", "oscuro": False,
                "texto": "Hoy viajás a Europa como siempre. La fecha de inicio se anuncia con seis meses de aviso."}),
    ("lamina", {"numero": 2, "titulo": "Qué es", "oscuro": False,
                "texto": "Una autorización online que vas a tramitar antes de viajar a Europa."}),
    ("lamina", {"numero": 3, "titulo": "Cuánto cuesta", "oscuro": False,
                "texto": "20 euros. Los menores de 18 y los mayores de 70 no lo pagan."}),
    ("lamina", {"numero": 4, "titulo": "Cuánto dura", "oscuro": False,
                "texto": "Tres años, o hasta que se venza tu pasaporte, lo que pase primero."}),
    ("lamina", {"numero": 5, "titulo": "Ojo con las estafas", "oscuro": False,
                "texto": "Cuando arranque, tramitalo solo en el sitio oficial de la Unión Europea."}),
    ("lamina", {"titulo": "Te avisamos", "etiqueta": "Escribinos", "oscuro": True,
                "texto": "Seguinos: apenas haya fecha, te lo contamos acá."}),
]

for p in piezas:
    if p.formato != "historias":
        n = len(p.texto.partition(NOTA)[0])
        print(p.id, "caracteres:", n)
problemas = {p.id: v for p in piezas if (v := revisar(p, None, HOY))}
if problemas:
    print(json.dumps(problemas, ensure_ascii=False, indent=2))
    raise SystemExit("Hay piezas con problemas: no se renderiza nada.")

(MES / "piezas-info-europa.json").write_text(
    json.dumps([p.__dict__ | {"fecha": p.fecha.isoformat()} for p in piezas], ensure_ascii=False, indent=2, default=str),
    encoding="utf-8")
for pid, laminas in renders.items():
    for i, (plantilla, datos) in enumerate(laminas, 1):
        render_png(plantilla, datos, MES / "piezas" / pid / f"{i:02d}-{plantilla}.png")
    print("render", pid, len(laminas), flush=True)
