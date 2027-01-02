"""Voz de «historia» (estilo narrador de TikTok): cada frase corta se sintetiza aparte, con su entonación,
y se une con silencios de verdad. Devuelve también el tiempo de cada palabra, para los subtítulos cinéticos.

Entrada (stdin): JSON {"frases": [{"t": "texto", "pausa": s?}], "voz": ..., "velocidad": ..., "tono": ..., "wav": ruta, "json": ruta}
  En el texto: *palabra* = palabra clave (solo para los subtítulos; la voz no la lee distinto), «|» = silencio extra.
Salida: wav mono 24 kHz y json {"frases": [{"ini", "fin", "palabras": [{"w", "t", "d", "clave"}]}], "total"}
"""
import asyncio, json, os, re, subprocess, sys, tempfile, array
import edge_tts

RATE = 24000
PAUSA = {".": 0.5, "?": 0.85, "!": 0.6, ":": 0.4, "…": 0.9, ",": 0.3}


def pcm(ruta):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"], capture_output=True, check=True).stdout


async def sintetiza(texto, voz, vel, tono, proxy):
    for intento in range(6):
        try:
            com = edge_tts.Communicate(texto, voz, rate=vel, pitch=tono, proxy=proxy, boundary="WordBoundary")
            audio, pal = bytearray(), []
            async for c in com.stream():
                if c["type"] == "audio": audio += c["data"]
                elif c["type"] == "WordBoundary": pal.append((c["text"], c["offset"] / 1e7, c["duration"] / 1e7))
            if audio: return bytes(audio), pal
        except Exception as e:
            print("   reintento", intento + 1, e, file=sys.stderr)
        await asyncio.sleep(2 + 2 * intento)
    raise RuntimeError("edge-tts no responde")


def recorta(b):
    a = array.array("h", b); umbral = 400; n = len(a)
    i = 0
    while i < n and abs(a[i]) < umbral: i += 1
    j = n - 1
    while j > i and abs(a[j]) < umbral: j -= 1
    i = max(0, i - int(0.03 * RATE)); j = min(n, j + int(0.08 * RATE))
    return a[i:j].tobytes(), i / RATE


async def main():
    d = json.load(sys.stdin)
    proxy = os.environ.get("proxy") or os.environ.get("HTTPS_PROXY")
    voz, vel, tono = d.get("voz", "es-ES-AlvaroNeural"), d.get("velocidad", "-6%"), d.get("tono", "-3Hz")
    tmp = tempfile.mkdtemp()
    salida, t, frases = bytearray(), 0.5, []
    salida += b"\0\0" * int(0.5 * RATE)
    for k, f in enumerate(d["frases"]):
        bruto = f["t"]
        claves = set(m.lower() for m in re.findall(r"\*([^*]+)\*", bruto))
        texto = re.sub(r"[*|]", "", bruto).strip()
        texto = re.sub(r"\s+", " ", texto)
        # entonación de narrador: preguntas más altas, frases cortísimas más lentas y graves, claves algo más graves
        def hz(v): return int(v.replace("Hz", ""))
        def pc(v): return int(v.replace("%", ""))
        nw = len(texto.split()); dT, dV = 0, 0
        if texto.endswith("?"): dT, dV = +9, -2
        elif nw <= 3: dT, dV = -5, -10
        elif claves: dT, dV = -2, -3
        t_ = f.get("tono", f"{hz(tono) + dT:+d}Hz"); v_ = f.get("velocidad", f"{pc(vel) + dV:+d}%")
        mp3, pal = await sintetiza(texto, voz, v_, t_, proxy)
        ruta = os.path.join(tmp, f"f{k}.mp3"); open(ruta, "wb").write(mp3)
        audio, corte = recorta(pcm(ruta))
        dur = len(audio) / 2 / RATE
        palabras = []
        for w, o, du in pal:
            limpia = w.lower().strip("¿?¡!.,:;…«»\"")
            palabras.append({"w": w, "t": round(t + o - corte, 3), "d": round(du, 3),
                             "clave": any(limpia and (limpia in c.split() or limpia == c) for c in claves)})
        frases.append({"ini": round(t, 3), "fin": round(t + dur, 3), "palabras": palabras, "texto": texto})
        salida += audio; t += dur
        fin = texto[-1] if texto[-1] in PAUSA else "."
        pausa = f.get("pausa", PAUSA.get(fin, 0.45)) + 0.9 * bruto.count("|")
        salida += b"\0\0" * int(pausa * RATE); t += pausa
        print(f"   frase {k + 1}/{len(d['frases'])}", flush=True)
    salida += b"\0\0" * int(1.5 * RATE); t += 1.5
    import wave
    w = wave.open(d["wav"], "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE); w.writeframes(bytes(salida)); w.close()
    json.dump({"frases": frases, "total": round(t, 3)}, open(d["json"], "w"), ensure_ascii=False)


asyncio.run(main())
