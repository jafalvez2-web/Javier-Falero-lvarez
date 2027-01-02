"""Voz clonada (XTTS-v2) para los vídeos «historia»: misma entrada y salida que tts_historia.py.
Cada frase se sintetiza aparte con la muestra de voz de referencia; los tiempos de cada palabra salen de
faster-whisper sobre el propio audio generado (o, si no cuadra, repartidos por longitud de palabra).
Entrada (stdin): JSON {"frases": [...], "muestra": ruta_wav, "wav": ruta, "json": ruta, "velocidad_clon": 1.0}
Uso personal: la muestra de voz la aporta el usuario.
"""
import os, re, sys, json, wave, array, subprocess, tempfile
os.environ.setdefault("COQUI_TOS_AGREED", "1")
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
import numpy as np

RATE = 24000
PAUSA = {".": 0.5, "?": 0.85, "!": 0.6, ":": 0.4, "…": 0.9, ",": 0.3}


def leer(ruta):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"], capture_output=True, check=True).stdout
    return np.frombuffer(b, np.int16)


def recorta(a):
    u = 500; idx = np.where(np.abs(a) > u)[0]
    if not len(idx): return a, 0.0
    i = max(0, idx[0] - int(.03 * RATE)); j = min(len(a), idx[-1] + int(.1 * RATE))
    return a[i:j], i / RATE


def main():
    d = json.load(sys.stdin)
    from TTS.api import TTS
    from faster_whisper import WhisperModel
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to("cpu")
    asr = WhisperModel("small", device="cpu", compute_type="int8")
    tmp = tempfile.mkdtemp(); vel = d.get("velocidad_clon", 1.0)
    salida = [np.zeros(int(.5 * RATE), np.int16)]; t = .5; frases = []
    import torch, difflib
    DI = [(r"ångströms", "angstroms"), (r"ångström", "angstrom"), (r"\bSAXS\b", "sacs"), (r"rayo X", "rayo equis"), (r"\bq\b", "cu")]
    norm = lambda x: re.sub(r"[^a-z0-9ñ ]", "", x.lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u")).split()
    def pieza(txt, k, v):
        """sintetiza una oración; la repite si la transcripción no coincide (balbuceos, palabras inventadas)"""
        dicho = txt
        for a_, b_ in DI: dicho = re.sub(a_, b_, dicho)
        mejor = None
        for intento in range(5):
            torch.manual_seed(1000 * k + 17 * intento)
            ruta = os.path.join(tmp, f"p{k}_{intento}.wav")
            tts.tts_to_file(text=dicho, speaker_wav=d["muestra"], language="es", file_path=ruta, speed=v, temperature=0.55 + 0.05 * intento)
            a, _ = recorta(leer(ruta))
            segs, _ = asr.transcribe(a.astype(np.float32) / 32768, language="es", word_timestamps=True, beam_size=1)
            ws = [w for s_ in segs for w in (s_.words or [])]
            oido, esperado = norm(" ".join(w.word for w in ws)), norm(dicho)
            r = difflib.SequenceMatcher(None, oido, esperado).ratio()
            largo = len(a) / RATE / max(1, len(esperado))
            nota = r - (0.3 if len(oido) > len(esperado) + 1 else 0) - (0.3 if largo > 0.9 else 0)
            if not mejor or nota > mejor[0]: mejor = (nota, a, ws)
            if r >= 0.85 and len(oido) <= len(esperado) + 1 and largo <= 0.9: break
        return mejor
    for k, f in enumerate(d["frases"]):
        bruto = f["t"]; texto = re.sub(r"\s+", " ", re.sub(r"[*|]", "", bruto)).strip()
        oraciones = [o.strip() for o in re.findall(r".+?(?:[.?!…]+(?=\s|$)|$)", texto) if o.strip()]
        trozos, palabras, t0 = [], [], t
        for j, o in enumerate(oraciones):
            nota, a, ws = pieza(o, 100 * k + j, f.get("velocidad_clon", vel))
            toks = o.split(); dur = len(a) / RATE
            if len(ws) == len(toks): tiempos = [(w.start, max(.05, w.end - w.start)) for w in ws]
            else:
                L = [len(x) + 2 for x in toks]; tot = sum(L); acc = 0; tiempos = []
                for x in L: tiempos.append((acc / tot * dur * .95, x / tot * dur * .95)); acc += x
            palabras += [{"w": w, "t": round(t + s0, 3), "d": round(du, 3), "clave": False} for w, (s0, du) in zip(toks, tiempos)]
            trozos.append(a); t += dur
            if j < len(oraciones) - 1:
                pz = {".": .38, "?": .6, "…": .6, "!": .45}.get(o[-1], .3); trozos.append(np.zeros(int(pz * RATE), np.int16)); t += pz
        frases.append({"ini": round(t0, 3), "fin": round(t, 3), "palabras": palabras, "texto": texto})
        salida += trozos
        fin = texto[-1] if texto[-1] in PAUSA else "."
        pausa = f.get("pausa", PAUSA.get(fin, .45)) + .9 * bruto.count("|")
        salida.append(np.zeros(int(pausa * RATE), np.int16)); t += pausa
        print(f"   frase {k + 1}/{len(d['frases'])}", flush=True)
    salida.append(np.zeros(int(1.5 * RATE), np.int16)); t += 1.5
    w = wave.open(d["wav"], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(np.concatenate(salida).tobytes()); w.close()
    json.dump({"frases": frases, "total": round(t, 3)}, open(d["json"], "w"), ensure_ascii=False)


main()
