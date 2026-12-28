"""Monta los videos de Pexels que manda Manuel sobre las láminas del especial v3.

Los archivos se llaman <sección>-<lámina>.mp4 (por ejemplo 1-03.mp4 = sección 1, lámina 3) y van en una carpeta.
Por cada video: recorte a 1080x1350 (cover), 7 segundos, la capa de texto de la lámina encima y audio mudo
(la música la pone Manuel a mano). Sale <lámina>-video.mp4 junto a los PNG. El cierre queda en PNG.
Uso: .venv/bin/python meses/2026-12/videos_especial_v3.py <carpeta_videos> [sección ...]
"""
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))
from veg.render import render_png  # noqa: E402

spec = importlib.util.spec_from_file_location("v3", RAIZ / "meses/2026-12/generar_especial_v3.py")
v3 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(v3)
DUR = 7


def montar(video, capa, salida):
    fc = ("[0]scale=1080:1350:force_original_aspect_ratio=increase,crop=1080:1350,fps=30,setsar=1[bg];"
          "[bg][1]overlay=0:0,format=yuv420p[v]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", str(video), "-i", str(capa),
                    "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-filter_complex", fc,
                    "-map", "[v]", "-map", "2", "-t", str(DUR), "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                    "-c:a", "aac", "-movflags", "+faststart", str(salida)], check=True)


if __name__ == "__main__":
    carpeta = Path(sys.argv[1])
    solo = set(sys.argv[2:])
    for pid in v3.SECCIONES:
        sec = pid.split("especial-")[1][0]
        if solo and sec not in solo:
            continue
        laminas = v3.datos_render(pid)
        destino = v3.MES / "piezas" / pid
        for i, (crudo, d) in enumerate(zip(v3.SECCIONES[pid]["laminas"], laminas), 1):
            if "creditos" in d:
                continue
            videos = sorted(carpeta.glob(f"{sec}-{i:02d}.*"))
            if not videos:
                print("sin video", pid, i)
                continue
            with tempfile.TemporaryDirectory() as tmp:
                capa = Path(tmp) / "capa.png"
                render_png(v3.plantilla(crudo), {**d, "capa": True}, capa, transparente=True)
                montar(videos[0], capa, destino / f"{i:02d}-video.mp4")
            print("video", pid, i, flush=True)
