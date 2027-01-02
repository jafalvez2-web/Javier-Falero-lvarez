"""Pasada final de limpieza de la voz clonada: escucha cada frase ya montada (Whisper) y silencia lo que
venga después de la última palabra esperada (XTTS a veces añade una coletilla inventada).
Uso suelto:  python3 limpia_voz.py <dir_trabajo> <guion.json>   (reescribe voz.wav)"""
import re, sys, json, wave, difflib
import numpy as np

RATE = 24000


def _norm(x):
    x = x.lower()
    for a, b in (("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u")): x = x.replace(a, b)
    return re.sub(r"[^a-z0-9ñ ]", "", x).split()


def limpia(wav, tiempos, textos, DI=(), asr=None, log=print):
    import scipy.signal as ss
    if asr is None:
        from faster_whisper import WhisperModel
        asr = WhisperModel("small", device="cpu", compute_type="int8")
    L = json.load(open(tiempos)); w = wave.open(wav); p = w.getparams()
    a = np.frombuffer(w.readframes(w.getnframes()), np.int16).copy(); w.close()
    n = 0
    for f, txt in zip(L["frases"], textos):
        dicho = re.sub(r"[*|]", "", txt)
        for x, y in DI: dicho = re.sub(x, y, dicho)
        esp = _norm(dicho)
        if not esp: continue
        i0, i1 = int(f["ini"] * RATE), int(f["fin"] * RATE)
        seg = ss.resample_poly(a[i0:i1].astype(np.float32) / 32768, 2, 3).astype(np.float32)
        ws = [x for s in asr.transcribe(seg, language="es", word_timestamps=True, beam_size=1)[0] for x in (s.words or [])]
        if not ws: continue
        oido = [(_norm(x.word) or [""])[-1] for x in ws]
        ult = esp[-1]
        js = [k for k, o in enumerate(oido) if o and (difflib.SequenceMatcher(None, o, ult).ratio() > .6 or (len(ult) > 3 and o.endswith(ult[-4:])))]
        if not js or js[-1] >= len(ws) - 1 or js[-1] < len(esp) - 2: continue  # la última palabra tiene que estar al final, no en medio
        # solo si lo que sobra son palabras que no están en el guion
        sobra = [o for o in oido[js[-1] + 1:] if o]
        if not sobra or all(o in esp for o in sobra): continue
        c = i0 + int((ws[js[-1]].end + .08) * RATE)
        if c >= i1: continue
        m = i1 - c; a[c:i1] = (a[c:i1] * np.clip(np.linspace(1, -15, m), 0, 1)).astype(np.int16)
        n += 1; log(f"   limpia: «{' '.join(sobra)}» tras «{f.get('texto', '')[:40]}»")
    o = wave.open(wav, "wb"); o.setparams(p); o.writeframes(a.tobytes()); o.close()
    return n


if __name__ == "__main__":
    d, gp = sys.argv[1], sys.argv[2]
    sys.path.insert(0, __file__.rsplit("/", 1)[0])
    g = json.load(open(gp))
    src = open(__file__.rsplit("/", 1)[0] + "/tts_clon.py").read()
    DI = eval(re.search(r"DI = (\[.*?\])\n", src).group(1))
    print(limpia(f"{d}/voz.wav", f"{d}/tiempos.json", [f["t"] for f in g["frases"]], DI), "frases limpiadas")
