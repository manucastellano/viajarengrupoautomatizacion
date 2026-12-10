"""Reel Beatleweek: fotos y tomas libres de Wikimedia Commons, con movimiento, color de cine y textos de marca.

Uso: python herramientas/reel_beatleweek.py <carpeta_fuentes> <salida>
La música ("While My Guitar Gently Weeps") se agrega en Instagram al publicar: el MP4 sale con audio mudo.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from veg.render import render_png  # noqa: E402

W, H, FPS = 1080, 1920, 30
XF = 0.6  # duración de cada fundido

# (fuente, segundos, movimiento, foco 0-1 horizontal, texto)
# movimiento: "izq"/"der" paneo, "in"/"out" zoom lento, "sube" paneo vertical (baja la cámara y revela lo de abajo)
TOMAS = [
    ("mathew-noche.jpg", 3.4, "in", 0.4, "Hay una semana al año en que Liverpool suena distinto."),
    ("tour:neon", 2.8, None, 0.5, "Fines de agosto: la Beatleweek."),
    ("pepperland-2025.jpg", 3.0, "der", 0.5, "Bandas de distintos países tocando a los Beatles."),
    ("mathew-beatleweek-2011.jpg", 2.8, "in", 0.5, "La ciudad entera en clave Beatle."),
    ("tour:escenario", 3.2, None, 0.45, "Música en vivo en The Cavern."),
    ("estatua.jpg", 2.8, "izq", 0.5, "Para los fans, la peregrinación de su vida."),
    ("penny-lane.jpg", 2.4, "sube", 0.5, "Las calles de las canciones."),
    ("strawberry.jpg", 2.4, "out", 0.5, None),
    ("freda.jpg", 3.0, "in", 0.3, "Un cóctel con Freda Kelly, la secretaria de los Beatles."),
    ("muelle-noche.jpg", 3.0, "izq", 0.5, "Y si nunca fuiste a Liverpool, empezá por acá."),
    ("abbey-road.jpg", 2.8, "in", 0.5, "De Londres a Liverpool, cruzando Abbey Road."),
]
CIERRE = 4.2

GRADE = ("eq=contrast=1.06:saturation=0.92:gamma=0.98,"
         "colorbalance=rs=-0.03:bs=0.05:rh=0.05:bh=-0.04,"
         "curves=all='0/0.035 0.5/0.5 1/0.965',vignette=PI/5,noise=alls=5:allf=t")


def ff(*a):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)


def toma_foto(img: Path, dur: float, mov: str, foco: float, out: Path):
    n = round(dur * FPS)
    k = 2  # trabajo al doble de resolución para que el movimiento no tiemble
    if mov in ("izq", "der"):
        # escala a 1.0x de alto; paneo horizontal por la foto
        sc = f"scale=-2:{H * k}"
        rango = f"(iw-{W * k})"
        x0, x1 = (f"{rango}*{max(0, foco - .18)}", f"{rango}*{min(1, foco + .18)}")
        if mov == "izq":
            x0, x1 = x1, x0
        crop = f"crop={W * k}:{H * k}:'{x0}+({x1}-{x0})*n/{n}':0"
        vf = f"{sc},{crop},scale={W}:{H}"
        ff("-loop", 1, "-i", img, "-vf", f"{vf},fps={FPS}", "-frames:v", n, "-pix_fmt", "yuv420p", out)
        return
    if mov == "sube":
        sc = f"scale=-2:{round(H * k * 1.15)}"
        crop = f"crop={W * k}:{H * k}:'(iw-{W * k})*{foco}':'(ih-{H * k})*n/{n}'"
        ff("-loop", 1, "-i", img, "-vf", f"{sc},{crop},scale={W}:{H},fps={FPS}", "-frames:v", n, "-pix_fmt", "yuv420p", out)
        return
    # zoom in / out centrado en el foco, con zoompan sobre la foto agrandada
    z0, z1 = (1.0, 1.12) if mov == "in" else (1.12, 1.0)
    big_h = H * 2
    zexp = f"{z0}+({z1}-{z0})*on/{n}"
    vf = (f"scale=-2:{big_h},crop='min(iw,{big_h}*{W}/{H})':{big_h}:'(iw-min(iw,{big_h}*{W}/{H}))*{foco}':0,"
          f"zoompan=z='{zexp}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':d={n}:s={W}x{H}:fps={FPS}")
    ff("-i", img, "-vf", vf, "-frames:v", n, "-pix_fmt", "yuv420p", out)


def toma_video(src: Path, dur: float, foco: float, out: Path):
    n = round(dur * FPS)
    # se descarta el 14 % inferior (subtítulos y marca de agua del video original)
    vf = (f"crop=iw:ih*0.86:0:0,scale=-2:{H},crop={W}:{H}:'(iw-{W})*{foco}':0,"
          f"setpts=PTS*1.25,fps={FPS}")  # un poco de cámara lenta, más cine
    ff("-i", src, "-vf", vf, "-frames:v", n, "-an", "-pix_fmt", "yuv420p", out)


def main(fuentes: Path, salida: Path):
    salida.mkdir(parents=True, exist_ok=True)
    tmp = salida / "tmp"
    tmp.mkdir(exist_ok=True)
    clips, durs = [], []
    for i, (src, dur, mov, foco, texto) in enumerate(TOMAS):
        base = tmp / f"b{i:02}.mp4"
        if src.startswith("tour:"):
            toma_video(fuentes / f"{src[5:]}.mp4", dur, foco, base)
        else:
            toma_foto(fuentes / src, dur, mov, foco, base)
        final = tmp / f"c{i:02}.mp4"
        if texto:
            png = render_png("subtitulo", {"texto": texto}, tmp / f"t{i:02}.png", transparente=True)
            # el texto entra con un fundido corto, después del corte
            ff("-i", base, "-loop", 1, "-i", png, "-filter_complex",
               f"[1:v]format=rgba,fade=in:st=0.35:d=0.45:alpha=1,fade=out:st={dur - 0.55:.2f}:d=0.35:alpha=1[t];"
               f"[0:v]{GRADE}[g];[g][t]overlay=0:0:shortest=1,format=yuv420p",
               "-frames:v", round(dur * FPS), final)
        else:
            ff("-i", base, "-vf", f"{GRADE},format=yuv420p", final)
        clips.append(final)
        durs.append(dur)

    cierre_png = render_png("placa_cierre", {"frase": "The Beatle Experience",
                                             "detalle": "De Londres a Liverpool · 25 de agosto al 4 de septiembre de 2027"},
                            tmp / "cierre.png")
    cierre = tmp / "cierre.mp4"
    ff("-loop", 1, "-i", cierre_png, "-vf",
       f"scale={W}:{H},zoompan=z='1.0+0.03*on/{round(CIERRE * FPS)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':"
       f"d={round(CIERRE * FPS)}:s={W}x{H}:fps={FPS},format=yuv420p", "-frames:v", round(CIERRE * FPS), cierre)
    clips.append(cierre)
    durs.append(CIERRE)

    # fundidos encadenados; antes del cierre, paso por negro
    entradas = sum((["-i", c] for c in clips), [])
    filtro, prev, t = "", "0:v", 0.0
    for j in range(1, len(clips)):
        t += durs[j - 1] - XF
        tipo = "fadeblack" if j == len(clips) - 1 else "fade"
        filtro += f"[{prev}][{j}:v]xfade=transition={tipo}:duration={XF}:offset={t:.2f}[x{j}];"
        prev = f"x{j}"
    total = t + durs[-1]
    filtro += f"[{prev}]fade=in:st=0:d=0.5,fade=out:st={total - 0.4:.2f}:d=0.4[v]"
    out = salida / "2026-12-reel-beatleweek.mp4"
    ff(*entradas, "-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=48000:cl=stereo",
       "-filter_complex", filtro, "-map", "[v]", "-map", f"{len(clips)}:a",
       "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", out)

    # portada: recorte vertical centrado en el cartel de neón del Cavern
    from PIL import Image
    im = Image.open(fuentes / "cavern-luces.jpg")
    ancho = round(im.height * W / H)
    x = min(im.width - ancho, max(0, round(im.width * 0.72 - ancho / 2)))
    foto = tmp / "portada-foto.jpg"
    im.crop((x, 0, x + ancho, im.height)).save(foto, quality=92)
    render_png("portada_reel", {"foto": str(foto.resolve()),
                                "etiqueta": "Liverpool · fines de agosto",
                                "titulo": "Beatleweek", "posicion": "abajo"},
               salida / "2026-12-reel-beatleweek-portada.png")
    print("ok", out, f"{total:.1f}s")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))
