"""Voz de «profesor» con edge-tts: cada oración se sintetiza aparte (así conserva su entonación) y se une con
pausas de verdad, más largas en los puntos y las preguntas, y más aún antes y después de lo importante.

Marcas en el texto de cada frase del guion:
  «|»          pausa larga (silencio para que se asiente una idea)
  **…**        idea clave: se dice algo más despacio y más grave, con pausa antes y después
  ¿…?          pregunta: tono algo más alto y pausa para que el alumno piense

Entrada (stdin): JSON [{"beats": ["frase 1", ...], "mp3": ruta, "json": ruta}]
argv: voz velocidad (p. ej. es-ES-AlvaroNeural -2%)
Salida: el audio de la escena y un json {"beats": [[ini, fin], ...]} en segundos.
"""
import asyncio, json, os, re, subprocess, sys, tempfile
import edge_tts

RATE = 24000
PAUSA = {".": 0.55, "?": 0.85, "!": 0.6, ":": 0.45, ";": 0.4, "…": 0.8, "|": 0.9}


def trozos(beat):
    """Divide una frase del guion en oraciones con su tipo: (texto, clave, pausa_despues)."""
    out = []
    partes = re.split(r"(\*\*.+?\*\*|\|)", beat)
    for p in partes:
        if not p or not p.strip():
            continue
        if p == "|":
            if out: out[-1][2] += PAUSA["|"]
            continue
        clave = p.startswith("**")
        p = p.strip("* ").strip()
        # oraciones: corta tras . ? ! : ; … (sin romper números como 2,6 o 0.5)
        for o in re.findall(r".+?(?:[.?!;…]+(?=\s|$)|:(?=\s)|$)", p):
            o = o.strip()
            if not o: continue
            fin = o[-1] if o[-1] in PAUSA else "."
            pausa = PAUSA.get(fin, 0.35)
            if clave: pausa += 0.25
            out.append([o, clave, pausa])
        if clave and out:
            # pausa también ANTES de la idea clave
            k = len(out) - len(re.findall(r".+?(?:[.?!;…]+(?=\s|$)|:(?=\s)|$)", p))
            if k > 0: out[k - 1][2] += 0.3
    return out


async def sintetiza(texto, voz, vel, tono, proxy, ruta):
    com = edge_tts.Communicate(texto, voz, rate=vel, pitch=tono, proxy=proxy)
    audio = bytearray()
    async for c in com.stream():
        if c["type"] == "audio": audio += c["data"]
    open(ruta, "wb").write(audio)


def pcm(ruta):
    return subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "s16le", "-ac", "1", "-ar", str(RATE), "-"], capture_output=True, check=True).stdout


def recorta(b):  # quita el silencio que edge deja al principio y al final de cada trozo
    import array
    a = array.array("h", b); umbral = 350
    i = 0
    while i < len(a) and abs(a[i]) < umbral: i += 1
    j = len(a) - 1
    while j > i and abs(a[j]) < umbral: j -= 1
    i = max(0, i - int(0.03 * RATE)); j = min(len(a), j + int(0.08 * RATE))
    return a[i:j].tobytes()


def mas(vel, d):
    v = int(vel.replace("%", "")) + d
    return f"{'+' if v >= 0 else ''}{v}%"


async def escena(t, voz, vel, proxy, sem):
    tmp = tempfile.mkdtemp()
    plan = []  # (beat, texto, clave, pausa, pregunta)
    for j, b in enumerate(t["beats"]):
        for o, clave, pausa in trozos(b):
            plan.append((j, o, clave, pausa))
    rutas = [os.path.join(tmp, f"{k}.mp3") for k in range(len(plan))]

    async def uno(k):
        j, o, clave, _ = plan[k]
        pregunta = o.endswith("?")
        v = mas(vel, -9) if clave else vel
        tono = "-2Hz" if clave else ("+6Hz" if pregunta else "+0Hz")
        async with sem:
            for intento in range(5):
                try:
                    await sintetiza(o, voz, v, tono, proxy, rutas[k]); return
                except Exception as e:
                    print(f"  reintento: {e}", file=sys.stderr); await asyncio.sleep(3 * (intento + 1))
            raise SystemExit("No se pudo sintetizar: " + o)

    await asyncio.gather(*(uno(k) for k in range(len(plan))))
    audio, t0, res = bytearray(), 0.0, [[None, None] for _ in t["beats"]]
    for k, (j, o, clave, pausa) in enumerate(plan):
        b = recorta(pcm(rutas[k]))
        ini = len(audio) / 2 / RATE
        audio += b
        fin = len(audio) / 2 / RATE
        if res[j][0] is None: res[j][0] = ini
        res[j][1] = fin
        audio += bytes(int(pausa * RATE) * 2)
    for j in range(len(res)):  # frases vacías
        if res[j][0] is None: res[j] = [res[j - 1][1] if j else 0.0] * 2
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "-", "-c:a", "libmp3lame", "-b:a", "96k", t["mp3"]], input=bytes(audio), check=True)
    json.dump({"beats": res}, open(t["json"], "w"))


async def main():
    voz, vel = sys.argv[1], sys.argv[2]
    proxy = os.environ.get("HTTPS_PROXY") or os.environ.get("https_proxy")
    trabajos = json.load(sys.stdin)
    sem = asyncio.Semaphore(int(os.environ.get("EDGE_PARALELO", "8")))
    for n, t in enumerate(trabajos):
        await escena(t, voz, vel, proxy, sem)
        print(f"  voz {n + 1}/{len(trabajos)}", flush=True)


asyncio.run(main())
