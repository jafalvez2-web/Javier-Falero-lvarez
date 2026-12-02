"""Voz neuronal de Microsoft (edge-tts), una escena de un tirón (sin cortes), con el instante de inicio y fin de cada frase.

Entrada (stdin): JSON [{"beats": ["frase 1", "frase 2", ...], "mp3": ruta, "json": ruta}]
argv: voz (p. ej. es-ES-AlvaroNeural) velocidad (p. ej. +5%)
Salida: el mp3 de la escena y un json {"beats": [[ini, fin], ...]} en segundos.
"""
import asyncio, json, os, re, sys
import edge_tts

norm = lambda s: re.sub(r"[^0-9a-záéíóúüñ]", "", s.lower())


async def escena(t, voz, vel, proxy):
    texto = " ".join(t["beats"])
    com = edge_tts.Communicate(texto, voz, rate=vel, proxy=proxy, boundary="WordBoundary")
    palabras, audio = [], bytearray()
    async for c in com.stream():
        if c["type"] == "audio":
            audio += c["data"]
        elif c["type"] == "WordBoundary":
            palabras.append((c["offset"] / 1e7, (c["offset"] + c["duration"]) / 1e7, norm(c["text"])))
    open(t["mp3"], "wb").write(audio)
    # repartir las palabras entre las frases comparando letras (robusto a cómo trocea el sintetizador)
    res, k = [], 0
    for b in t["beats"]:
        objetivo, acum, ini, fin = len(norm(b)), 0, None, None
        while k < len(palabras) and (acum < objetivo or objetivo == 0):
            p = palabras[k]
            if ini is None: ini = p[0]
            fin = p[1]; acum += len(p[2]); k += 1
            if objetivo == 0: break
        if ini is None: ini = fin = (res[-1][1] if res else 0.0)
        res.append([ini, fin])
    json.dump({"beats": res}, open(t["json"], "w"))


async def main():
    voz, vel = sys.argv[1], sys.argv[2]
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    trabajos = json.load(sys.stdin)
    sem = asyncio.Semaphore(int(os.environ.get("EDGE_PARALELO", "6")))  # varias escenas a la vez
    hechas = [0]

    async def una(i, t):
        async with sem:
            for intento in range(5):
                try:
                    await escena(t, voz, vel, proxy); break
                except Exception as e:  # cortes de red: reintentar
                    print(f"  reintento escena {i}: {e}", file=sys.stderr); await asyncio.sleep(3 * (intento + 1))
            else:
                raise SystemExit(f"No se pudo sintetizar la escena {i}")
            hechas[0] += 1
            print(f"  voz {hechas[0]}/{len(trabajos)}", flush=True)

    await asyncio.gather(*(una(i, t) for i, t in enumerate(trabajos)))


asyncio.run(main())
