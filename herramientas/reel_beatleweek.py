"""Reel Beatleweek: fotos y tomas libres de Wikimedia Commons, con movimiento, color de cine y textos de marca.

Uso: python herramientas/reel_beatleweek.py <carpeta_fuentes> <salida> [musica.mp3]
Con música, los cortes caen sobre las frases de "While My Guitar Gently Weeps" (versión Love):
la guitarra arranca en el segundo 4,5 del archivo, la voz en el 17,6 y el segundo "gently weeps" en el 42,4.
Sin música, el MP4 sale con audio mudo.
"""
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from veg.render import render_png  # noqa: E402

W, H, FPS = 1080, 1920, 30
XF = 1.2  # duración de cada fundido (lentos)
MUSICA_DESDE = 4.3  # segundo del tema donde arranca el reel (justo antes de la guitarra)

# (fuente, segundo del reel en que entra la toma = centro del fundido, movimiento, foco 0-1 horizontal, texto)
# movimiento: "izq"/"der" paneo, "in"/"out" zoom lento, "sube" paneo vertical (baja la cámara y revela lo de abajo)
TOMAS = [
    ("mathew-noche.jpg", 0.0, "in", 0.4, "Cada fin de agosto, Liverpool vive la Beatleweek."),
    ("pepperland-2025.jpg", 4.2, "der", 0.5, "Muchos viajan para ver los conciertos."),
    ("tour:neon", 8.4, None, 0.5, "Nosotros te proponemos otra cosa."),
    ("mathew-beatleweek-2011.jpg", 12.8, "in", 0.5, "No solo vivir la Beatleweek…"),  # entra la voz
    ("estatua.jpg", 17.0, "izq", 0.5, "Junto a Alejandra Peñalva y Myrna Cappiello, las hermanas más fanáticas de los Beatles."),
    ("tour:escenario", 21.4, None, 0.55, "…vivir The Beatle Experience."),  # "while my guitar gently weeps"
    ("penny-lane.jpg", 26.2, "sube", 0.5, "Con una guía especializada que conoce cada historia."),
    ("strawberry.jpg", 28.6, "out", 0.5, None),
    ("freda.jpg", 30.8, "in", 0.3, "Encuentros únicos, como un cóctel con Freda Kelly."),
    ("muelle-noche.jpg", 34.2, "izq", 0.5, "Noches distintas, lejos de la programación de siempre."),
    ("abbey-road.jpg", 37.0, "in", 0.5, "Londres y Liverpool, desde otra mirada."),
]
CIERRE_EN = 39.8  # "still my guitar gently weeps"
TOTAL = 45.0  # termina antes de la estrofa siguiente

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
    largo = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(src)],
                                 capture_output=True, text=True, check=True).stdout)
    lento = max(1.25, dur / (largo - 0.15))  # cámara lenta: al menos 1,25x, más si la toma es corta
    # se descarta el 14 % inferior (subtítulos y marca de agua del video original)
    vf = (f"crop=iw:ih*0.86:0:0,scale=-2:{H},crop={W}:{H}:'(iw-{W})*{foco}':0,"
          f"setpts=PTS*{lento:.3f},")
    # si hay que estirar mucho, se interpolan cuadros para que la cámara lenta no se trabe
    vf += f"minterpolate=fps={FPS}:mi_mode=mci:mc_mode=aobmc:vsbmc=1" if lento > 1.5 else f"fps={FPS}"
    ff("-i", src, "-vf", vf, "-frames:v", n, "-an", "-pix_fmt", "yuv420p", out)


def main(fuentes: Path, salida: Path, musica: Path | None = None):
    salida.mkdir(parents=True, exist_ok=True)
    tmp = salida / "tmp"
    tmp.mkdir(exist_ok=True)
    clips, durs = [], []
    cortes = [t for _, t, *_ in TOMAS] + [CIERRE_EN]
    for i, (src, _, mov, foco, texto) in enumerate(TOMAS):
        # cada toma cubre medio fundido antes y medio después de su tramo
        dur = cortes[i + 1] - cortes[i] + (XF if i else XF / 2)
        base = tmp / f"b{i:02}.mp4"
        if src.startswith("tour:"):
            toma_video(fuentes / f"{src[5:]}.mp4", dur, foco, base)
        else:
            toma_foto(fuentes / src, dur, mov, foco, base)
        final = tmp / f"c{i:02}.mp4"
        if texto:
            png = render_png("subtitulo", {"texto": texto}, tmp / f"t{i:02}.png", transparente=True)
            # el texto entra y sale a mitad de cada fundido, así nunca se pisan dos textos
            ff("-i", base, "-loop", 1, "-i", png, "-filter_complex",
               f"[1:v]format=rgba,fade=in:st={(XF / 2 if i else 0.4):.2f}:d=0.45:alpha=1,"
               f"fade=out:st={dur - XF / 2 - 0.45:.2f}:d=0.45:alpha=1[t];"
               f"[0:v]{GRADE}[g];[g][t]overlay=0:0:shortest=1,format=yuv420p",
               "-frames:v", round(dur * FPS), final)
        else:
            ff("-i", base, "-vf", f"{GRADE},format=yuv420p", final)
        clips.append(final)
        durs.append(dur)

    cierre_png = render_png("placa_cierre", {"frase": "The Beatle Experience",
                                             "detalle": "Con Alejandra Peñalva y Myrna Cappiello · "
                                                        "25 de agosto al 4 de septiembre de 2027"},
                            tmp / "cierre.png")
    CIERRE = TOTAL - CIERRE_EN + XF / 2
    cierre = tmp / "cierre.mp4"
    ff("-loop", 1, "-i", cierre_png, "-vf",
       f"scale={W}:{H},zoompan=z='1.0+0.03*on/{round(CIERRE * FPS)}':x='(iw-iw/zoom)/2':y='(ih-ih/zoom)/2':"
       f"d={round(CIERRE * FPS)}:s={W}x{H}:fps={FPS},format=yuv420p", "-frames:v", round(CIERRE * FPS), cierre)
    clips.append(cierre)
    durs.append(CIERRE)

    # fundidos encadenados; antes del cierre, paso por negro
    entradas = sum((["-i", c] for c in clips), [])
    filtro, prev = "", "0:v"
    for j in range(1, len(clips)):
        t = cortes[j] - XF / 2
        tipo = "fadeblack" if j == len(clips) - 1 else "fade"
        filtro += f"[{prev}][{j}:v]xfade=transition={tipo}:duration={XF}:offset={t:.2f}[x{j}];"
        prev = f"x{j}"
    total = TOTAL
    filtro += f"[{prev}]fade=in:st=0:d=0.8,fade=out:st={total - 1.0:.2f}:d=1.0[v]"
    out = salida / "2026-12-reel-beatleweek.mp4"
    if musica:
        audio = ["-ss", MUSICA_DESDE, "-t", f"{total:.2f}", "-i", musica]
        filtro += (f";[{len(clips)}:a]afade=in:st=0:d=0.2,afade=out:st={total - 3.5:.2f}:d=3.5,"
                   f"loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
        mapa_a = "[a]"
    else:
        audio = ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=r=48000:cl=stereo"]
        mapa_a = f"{len(clips)}:a"
    ff(*entradas, *audio,
       "-filter_complex", filtro, "-map", "[v]", "-map", mapa_a,
       "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-profile:v", "high", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-t", f"{total:.2f}", "-movflags", "+faststart", out)

    # portada: recorte vertical centrado en el cartel de neón del Cavern
    from PIL import Image
    im = Image.open(fuentes / "cavern-luces.jpg")
    ancho = round(im.height * W / H)
    x = min(im.width - ancho, max(0, round(im.width * 0.72 - ancho / 2)))
    foto = tmp / "portada-foto.jpg"
    im.crop((x, 0, x + ancho, im.height)).save(foto, quality=92)
    render_png("portada_reel", {"foto": str(foto.resolve()),
                                "etiqueta": "No solo vivir la Beatleweek…",
                                "titulo": "The Beatle Experience", "posicion": "abajo"},
               salida / "2026-12-reel-beatleweek-portada.png")
    print("ok", out, f"{total:.1f}s")


if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3]) if len(sys.argv) > 3 else None)
