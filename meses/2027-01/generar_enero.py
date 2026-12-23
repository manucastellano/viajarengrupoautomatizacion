"""Genera las piezas de enero 2027 (estilo revista). Uso: .venv/bin/python meses/2027-01/generar_enero.py [id ...]"""
import json
import sys
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
sys.path.insert(0, str(Path(__file__).parent))

from contenido import NOTA, PIEZAS  # noqa: E402
from veg.modelos import Pieza  # noqa: E402
from veg.render import render_png  # noqa: E402
from veg.revisor import revisar  # noqa: E402

HOY = date(2026, 12, 22)
MES = RAIZ / "meses" / "2027-01"
FOTOS = json.loads((MES / "fotos.json").read_text(encoding="utf-8"))
CLAVES_FOTO = ("foto", "foto_arriba", "foto_abajo")


def ruta(clave):
    return RAIZ / FOTOS[clave]["archivo"]


def credito(clave):
    f = FOTOS[clave]
    return f"Foto: {f['autor']} ({f['licencia']}), vía Wikimedia Commons."


def fotos_de(laminas):
    usadas = []
    for _, d in laminas:
        for k in CLAVES_FOTO:
            if d.get(k) and d[k] not in usadas:
                usadas.append(d[k])
    return usadas


def preparar(d):
    d = dict(d)
    claves = [d[k] for k in CLAVES_FOTO if d.get(k)]
    for k in CLAVES_FOTO:
        if d.get(k):
            d[k] = ruta(d[k])
    if claves and d.get("modo") != "cierre":
        d["credito"] = " · ".join(credito(c).removesuffix(", vía Wikimedia Commons.").removeprefix("Foto: ")
                                  for c in claves)
    elif d.get("credito") is True:
        d.pop("credito")
    return d


piezas, problemas = [], {}
solo = set(sys.argv[1:])
for spec in PIEZAS:
    texto = spec["texto"]
    usadas = fotos_de(spec["laminas"])
    if spec["formato"] in ("carrusel", "post") and usadas:
        creditos = "Fotos: " + "; ".join(credito(c).removeprefix("Foto: ").removesuffix(" vía Wikimedia Commons.")
                                         .rstrip(",") for c in usadas) + ", vía Wikimedia Commons."
        texto += "\n\n" + creditos
    if spec.get("nota"):
        texto += NOTA + spec["nota"]
    p = Pieza(id=spec["id"], fecha=date.fromisoformat(spec["fecha"]), hora=spec["hora"], formato=spec["formato"],
              pilar=spec["pilar"], tema=spec["tema"], titulo=spec["titulo"], texto=texto,
              hashtags=spec.get("hashtags", []), programa=spec.get("programa"))
    piezas.append((p, spec["laminas"]))
    if not p.formato.startswith("LinkedIn"):
        caption = texto.partition(NOTA)[0]
        v = revisar(p, None, HOY)
        if p.formato != "historias" and not 400 <= len(caption) <= 1200:
            v.append(f"caption de {len(caption)} caracteres")
        if v:
            problemas[p.id] = v

if problemas:
    print(json.dumps(problemas, ensure_ascii=False, indent=2))
    raise SystemExit("Hay piezas con problemas: no se renderiza nada.")

piezas.sort(key=lambda x: (x[0].fecha, x[0].hora))
(MES / "piezas.json").write_text(json.dumps(
    [p.__dict__ | {"fecha": p.fecha.isoformat()} for p, _ in piezas], ensure_ascii=False, indent=2), encoding="utf-8")
for p, laminas in piezas:
    if solo and p.id not in solo:
        continue
    carpeta = MES / "piezas" / p.id
    for viejo in carpeta.glob("*.png"):
        viejo.unlink()
    for i, (plantilla, datos) in enumerate(laminas, 1):
        render_png(plantilla, preparar(datos), carpeta / f"{i:02d}-{plantilla}.png")
    print("render", p.id, len(laminas), flush=True)
print(len(piezas), "piezas")
