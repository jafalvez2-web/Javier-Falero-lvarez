"""Sintetiza un lote de frases con Kokoro. Entrada (stdin): JSON [{"texto","wav"}], argv: voz velocidad."""
import json, os, sys
import soundfile as sf
from kokoro_onnx import Kokoro
d = os.path.join(os.path.dirname(os.path.abspath(__file__)), "modelos")
k = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
voz, vel = sys.argv[1], float(sys.argv[2])
for i, t in enumerate(json.load(sys.stdin)):
    audio, sr = k.create(t["texto"], voice=voz, speed=vel, lang="es")
    sf.write(t["wav"], audio, sr)
    print(f"{i + 1}", flush=True)
