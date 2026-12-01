#!/usr/bin/env python3
"""Descarga un vídeo de NotebookLM compartido en Google Drive, saca fotogramas
y transcribe la narración para revisarlo contra el guion.

Uso:
    python3 herramientas/revisar_video.py <enlace de Drive o ruta .mp4> <nombre> [--guion guion.pdf] [--modelo small] [--cada 6]

Ejemplo:
    python3 herramientas/revisar_video.py "https://drive.google.com/file/d/ID/view" inmuno_t13_v4

Genera:
    notebooklm/revisiones/<nombre>/transcripcion.txt        texto seguido (lo que dijo la voz)
    notebooklm/revisiones/<nombre>/transcripcion_tiempos.txt con marcas [mm:ss]
    notebooklm/revisiones/<nombre>/datos.txt                duración, palabras, palabras/min
    <scratch>/<nombre>/video.mp4 y hojas_NN.jpg             vídeo y hojas de 9 fotogramas (no se suben a git)

Requisitos: ffmpeg, `pip install faster-whisper`, y en la red del entorno:
drive.google.com, drive.usercontent.google.com, huggingface.co, cdn-lfs.hf.co,
cdn-lfs-us-1.hf.co, cas-bridge.xethub.hf.co (para bajar el modelo Whisper la 1.ª vez).
"""
import argparse
import os
import re
import subprocess
import sys
import urllib.request

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")  # el protocolo Xet usa hosts no permitidos

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRATCH = os.environ.get("REVISAR_SCRATCH", "/tmp/revisar_video")


def id_drive(enlace):
    for pat in (r"/file/d/([\w-]+)", r"[?&]id=([\w-]+)", r"/d/([\w-]+)"):
        m = re.search(pat, enlace)
        if m:
            return m.group(1)
    return None


def descargar(enlace, destino):
    fid = id_drive(enlace)
    if not fid:
        sys.exit("No reconozco el enlace de Drive.")
    url = f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t"
    subprocess.run(["curl", "-sL", "-m", "900", "-o", destino, url], check=True)
    with open(destino, "rb") as f:
        cabeza = f.read(200).lower()
    if b"<html" in cabeza or b"<!doctype" in cabeza:
        os.remove(destino)
        sys.exit("Drive pide iniciar sesión: el archivo NO está compartido como "
                 "«Cualquier persona con el enlace». Cámbialo en Compartir → Acceso general.")


def duracion(video):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", video], capture_output=True, text=True, check=True)
    return float(out.stdout.strip())


def hojas(video, carpeta, cada):
    fot = os.path.join(carpeta, "fotogramas")
    os.makedirs(fot, exist_ok=True)
    for f in os.listdir(fot):
        os.remove(os.path.join(fot, f))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf",
                    f"fps=1/{cada},scale=640:360,drawtext=text='%{{pts\\:hms}}':x=5:y=5:"
                    "fontsize=20:fontcolor=red:box=1:boxcolor=white",
                    "-q:v", "3", os.path.join(fot, "t_%03d.jpg")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-pattern_type", "glob", "-i",
                    os.path.join(fot, "t_*.jpg"), "-vf", "tile=3x3", "-q:v", "3",
                    os.path.join(carpeta, "hojas_%02d.jpg")], check=True)
    return sorted(f for f in os.listdir(carpeta) if f.startswith("hojas_"))


def glosario(guion):
    """Siglas y términos técnicos del guion, para que Whisper los escriba bien."""
    base = ["JAK-STAT", "STAT5", "NF-κB", "IL-1", "IL-2", "IL-6", "TNF", "TNFR1", "MyD88"]
    if not guion or not os.path.exists(guion):
        return ", ".join(base)
    if guion.endswith(".pdf"):
        texto = subprocess.run(["pdftotext", guion, "-"], capture_output=True, text=True).stdout
    else:
        texto = open(guion, encoding="utf-8").read()
    terminos = re.findall(r"\b(?=[A-Za-z0-9-]*[A-Z][A-Za-z0-9-]*[A-Z0-9])[A-Za-z][A-Za-z0-9-]{1,14}\b", texto)
    comunes = {"GUION", "DEL", "VIDEO", "VÍDEO", "TODOS", "HABLA", "ESCUCHA", "VIAJA", "FRENA",
               "BLOQUE", "DE", "EXAMEN", "IMPORTANTE", "II", "III", "LA", "EL", "LOS", "LAS", "UN", "UNA"}
    vistos = []
    for x in base + terminos:
        if x not in vistos and x not in comunes:
            vistos.append(x)
    return ", ".join(vistos)[:800]


# Errores de oído típicos de Whisper con siglas. Añadir aquí los que vayan saliendo.
CORRECCIONES = {
    r"\b(?:hack|jack|yac|jak)[- ]?stat+\b": "JAK-STAT",
    r"\bNF[- ]?kappa[- ]?beta\b": "NF-κB (el narrador dice «kappa beta»)",
    r"\bFAD\b": "FADD",
    r"\bmaid[- ]?88\b": "MyD88",
}


def corregir(texto):
    for patron, bueno in CORRECCIONES.items():
        texto = re.sub(patron, bueno, texto, flags=re.I)
    return texto


def transcribir(video, carpeta, modelo, vocab=""):
    wav = os.path.join(carpeta, "audio.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vn", "-ac", "1",
                    "-ar", "16000", wav], check=True)
    from faster_whisper import WhisperModel
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    import wave
    import numpy as np
    with wave.open(wav, "rb") as w:  # se lee a mano: la versión de PyAV puede no ser compatible
        audio = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768.0
    segs, _ = m.transcribe(audio, language="es", vad_filter=True, beam_size=5,
                           initial_prompt=("Términos: " + vocab) if vocab else None)
    lineas, texto = [], []
    for s in segs:
        t = corregir(s.text.strip())
        lineas.append(f"[{int(s.start // 60):02d}:{int(s.start % 60):02d}] {t}")
        texto.append(t)
    return lineas, " ".join(texto)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fuente", help="enlace de Google Drive o ruta a un .mp4")
    ap.add_argument("nombre", help="nombre corto de la revisión, p. ej. inmuno_t13_v4")
    ap.add_argument("--modelo", default="small", help="tiny/base/small/medium (small por defecto)")
    ap.add_argument("--cada", type=int, default=6, help="segundos entre fotogramas")
    ap.add_argument("--guion", help="PDF o .md del guion subido: sus siglas se usan como glosario")
    ap.add_argument("--sin-audio", action="store_true")
    a = ap.parse_args()

    tmp = os.path.join(SCRATCH, a.nombre)
    os.makedirs(tmp, exist_ok=True)
    salida = os.path.join(RAIZ, "notebooklm", "revisiones", a.nombre)
    os.makedirs(salida, exist_ok=True)

    if os.path.exists(a.fuente):
        video = os.path.abspath(a.fuente)
    else:
        video = os.path.join(tmp, "video.mp4")
        print("Descargando de Drive…", flush=True)
        descargar(a.fuente, video)

    dur = duracion(video)
    print(f"Duración: {int(dur // 60)} min {int(dur % 60)} s", flush=True)
    lista = hojas(video, tmp, a.cada)
    print(f"Hojas de fotogramas ({len(lista)}): {tmp}/hojas_NN.jpg", flush=True)

    datos = [f"Fuente: {a.fuente}", f"Duración: {int(dur // 60)} min {int(dur % 60)} s",
             f"Hojas de fotogramas: {len(lista)} (en {tmp}, no se suben a git)"]
    if not a.sin_audio:
        print(f"Transcribiendo con Whisper «{a.modelo}» (tarda unos minutos)…", flush=True)
        lineas, texto = transcribir(video, tmp, a.modelo, glosario(a.guion))
        open(os.path.join(salida, "transcripcion_tiempos.txt"), "w").write("\n".join(lineas) + "\n")
        open(os.path.join(salida, "transcripcion.txt"), "w").write(texto + "\n")
        n = len(texto.split())
        datos += [f"Palabras narradas: {n}", f"Ritmo: {n / (dur / 60):.0f} palabras/min",
                  f"Modelo: faster-whisper {a.modelo} (puede confundir siglas: revisar IL-, STAT, CXCL…)"]
    open(os.path.join(salida, "datos.txt"), "w").write("\n".join(datos) + "\n")
    print("\n".join(datos))
    print(f"Resultados en {salida}")


if __name__ == "__main__":
    main()
