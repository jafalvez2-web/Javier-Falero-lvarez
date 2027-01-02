// Vídeo «historia»: guion (frases cortas) → voz frase a frase con tiempos de palabra → fotogramas en paralelo → MP4
//   node herramientas/video/historia_render.js videos/<x>/historia.json [--fps 30] [--salida ruta.mp4] [--hilos 4] [--muestra 2]
const fs = require("fs"), path = require("path"), { spawn, spawnSync } = require("child_process");
const { chromium } = require("playwright");
const AQUI = __dirname, args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const gp = path.resolve(args[0]), guion = JSON.parse(fs.readFileSync(gp));
const TRAB = process.env.VIDEO_TRABAJO || path.join(path.dirname(gp), ".trabajo_" + guion.nombre); fs.mkdirSync(TRAB, { recursive: true });
const SALIDA = path.resolve(opt("--salida", path.join(TRAB, guion.nombre + ".mp4")));
const FPS = +opt("--fps", 30), HILOS = +opt("--hilos", require("os").cpus().length);
const run = (c, a, o) => { const r = spawnSync(c, a, Object.assign({ stdio: "inherit" }, o)); if (r.status) throw new Error(c + " falló"); };

(async () => {
  // 1) voz (se reutiliza si el texto no ha cambiado)
  const wav = path.join(TRAB, "voz.wav"), tj = path.join(TRAB, "tiempos.json"), firma = path.join(TRAB, "firma.txt");
  const f = JSON.stringify([guion.voz, guion.frases.map(x => [x.t, x.pausa])]);
  if (!fs.existsSync(tj) || !fs.existsSync(firma) || fs.readFileSync(firma, "utf8") !== f) {
    console.log("1) Voz");
    run("python3", [path.join(AQUI, "tts_historia.py")], { input: JSON.stringify(Object.assign({ frases: guion.frases, wav, json: tj }, guion.voz)), stdio: ["pipe", "inherit", "inherit"] });
    fs.writeFileSync(firma, f);
  }
  const linea = JSON.parse(fs.readFileSync(tj)); const total = linea.total;
  console.log(`   duración: ${Math.floor(total / 60)} min ${Math.round(total % 60)} s`);
  // 2) fondo sonoro: un zumbido grave que respira (sin música con derechos), muy por debajo de la voz
  const fondo = path.join(TRAB, "fondo.wav");
  run("ffmpeg", ["-v", "error", "-y", "-f", "lavfi", "-i",
    `aevalsrc='0.5*(0.55+0.45*sin(2*PI*0.06*t))*(0.30*sin(2*PI*55*t)+0.18*sin(2*PI*82.4*t+sin(2*PI*0.2*t))+0.10*sin(2*PI*110.2*t)+0.05*sin(2*PI*164.8*t))':s=24000:d=${total.toFixed(2)}`,
    "-af", "lowpass=f=400,volume=0.22", fondo]);
  const audio = path.join(TRAB, "mezcla.m4a");
  run("ffmpeg", ["-v", "error", "-y", "-i", wav, "-i", fondo, "-filter_complex", "[0]loudnorm=I=-16:TP=-1.5[v];[v][1]amix=inputs=2:duration=first:normalize=0[a]", "-map", "[a]", "-c:a", "aac", "-b:a", "160k", audio]);

  const lanza = async () => {
    const nv = await chromium.launch({ executablePath: fs.existsSync("/opt/pw-browsers/chromium") ? "/opt/pw-browsers/chromium" : undefined, args: ["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"] });
    const pg = await nv.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
    pg.on("pageerror", e => console.log("PAGEERR", e.message));
    await pg.goto("file://" + path.join(AQUI, "historia.html"));
    await pg.evaluate(([g, l]) => window.inicia(g, l), [guion, linea]);
    return [nv, pg];
  };
  const muestra = opt("--muestra", null);
  if (muestra) { // hoja de fotogramas cada N segundos (revisión interna)
    const [nv, pg] = await lanza(); const dir = path.join(TRAB, "muestra"); fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir);
    let k = 0; for (let t = .6; t < total; t += +muestra) { await pg.evaluate(x => window.situa(x), t); await pg.screenshot({ path: path.join(dir, `m${String(k++).padStart(3, "0")}.png`) }); }
    await nv.close(); console.log("muestra:", dir, k); return;
  }
  console.log("3) Fotogramas");
  const N = Math.ceil(total * FPS), t0 = Date.now(); let hechos = 0;
  const tramo = async k => {
    const a = Math.floor(k * N / HILOS), b = Math.floor((k + 1) * N / HILOS), seg = path.join(TRAB, `tramo_${k}.mp4`);
    const [nv, pg] = await lanza();
    const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p", "-r", String(FPS), "-threads", "1", seg], { stdio: ["pipe", "inherit", "inherit"] });
    for (let i = a; i < b; i++) {
      await pg.evaluate(x => window.situa(x), i / FPS);
      const img = await pg.screenshot({ type: "jpeg", quality: 92 });
      if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once("drain", r));
      if (++hechos % (FPS * 15) === 0) console.log(`   ${Math.round(100 * hechos / N)} %  (${(hechos / ((Date.now() - t0) / 1000)).toFixed(0)} fps)`);
    }
    ff.stdin.end(); await new Promise(r => ff.on("close", r)); await nv.close(); return seg;
  };
  const tramos = await Promise.all([...Array(HILOS).keys()].map(tramo));
  const lista = path.join(TRAB, "tramos.txt"); fs.writeFileSync(lista, tramos.map(s => `file '${s}'`).join("\n"));
  run("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-i", audio, "-c:v", "copy", "-c:a", "copy", "-shortest", "-movflags", "+faststart", SALIDA]);
  tramos.forEach(s => fs.unlinkSync(s));
  console.log("Listo:", SALIDA, `(${Math.round((Date.now() - t0) / 60000)} min)`);
})().catch(e => { console.error(e); process.exit(1); });
