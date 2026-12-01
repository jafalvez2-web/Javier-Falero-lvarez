#!/usr/bin/env node
// Genera un vídeo explicativo animado a partir de un guion JSON.
//   node herramientas/video/render.js videos/<nombre>/guion.json [--fps 25] [--salida ruta.mp4] [--solo 0-3] [--subtitulos]
// Pasos: 1) voz de cada frase (caché)  2) línea temporal  3) audio completo
//        4) fotogramas animados con Chromium  5) MP4 con ffmpeg  6) subtítulos .srt
"use strict";
const fs = require("fs"), path = require("path"), crypto = require("crypto");
const { spawnSync, spawn } = require("child_process");
const { chromium } = require("playwright");

const AQUI = __dirname;
const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? args[i + 1] : d; };
const flag = n => args.includes(n);
const guionPath = path.resolve(args[0] || "");
if (!fs.existsSync(guionPath)) { console.error("Uso: node render.js guion.json"); process.exit(1); }
const guion = JSON.parse(fs.readFileSync(guionPath, "utf8"));
const FPS = +opt("--fps", guion.fps || 25);
const TRABAJO = process.env.VIDEO_TRABAJO || path.join(path.dirname(guionPath), ".trabajo");
const SALIDA = path.resolve(opt("--salida", path.join(TRABAJO, (guion.nombre || "video") + ".mp4")));
const RATE = 24000;
const PAUSA_FRASE = guion.pausa_frase ?? 0.3, PAUSA_ESCENA = guion.pausa_escena ?? 0.7, PAUSA_INICIO = 0.4;
if (flag("--subtitulos")) guion.subtitulos = true;
const solo = opt("--solo"); // p. ej. "0-3" para renderizar solo esas escenas
if (solo) { const [a, b] = solo.split("-").map(Number); guion.escenas = guion.escenas.slice(a, (b ?? a) + 1); }
fs.mkdirSync(path.join(TRABAJO, "voz"), { recursive: true });

const run = (cmd, a, o = {}) => { const r = spawnSync(cmd, a, { encoding: "utf8", maxBuffer: 1 << 28, ...o }); if (r.status !== 0) throw new Error(`${cmd} falló: ${r.stderr || r.stdout}`); return r.stdout; };
const tts = require("./tts.js");

// Texto que se lee: sin marcas de formato
const limpio = s => s.replace(/\*\*/g, "").replace(/\[(?:verde|morado|naranja|rojo|azul)\]|\[\/\]/g, "");

async function voces() {
  const voz = guion.voz || { motor: "kokoro", voz: "em_alex" };
  const trabajos = [];
  guion.escenas.forEach((e, i) => e.beats.forEach((b, j) => {
    const texto = limpio(b.lee || b.texto);
    const h = crypto.createHash("sha1").update(JSON.stringify([voz, tts.paraLeer(texto)])).digest("hex").slice(0, 16);
    trabajos.push({ i, j, texto, wav: path.join(TRABAJO, "voz", h + ".wav") });
  }));
  const pend = trabajos.filter(t => !fs.existsSync(t.wav)).length;
  console.log(`   ${trabajos.length} frases (${pend} nuevas, el resto en caché)`);
  await tts.lote(trabajos, voz);
  return trabajos;
}

function pcm(wav) { // → Buffer s16le mono 24 kHz
  return spawnSync("ffmpeg", ["-v", "error", "-i", wav, "-f", "s16le", "-ac", "1", "-ar", String(RATE), "-"], { maxBuffer: 1 << 28 }).stdout;
}

async function main() {
  console.log(`Guion: ${guion.escenas.length} escenas, ${guion.escenas.reduce((n, e) => n + e.beats.length, 0)} frases`);
  const PREVIA = flag("--previa");
  console.log(PREVIA ? "1) Previa: sin voz (3,5 s por frase)" : "1) Voz");
  const trabajos = PREVIA ? [] : await voces();

  console.log("2) Línea temporal y audio");
  const silencio = s => Buffer.alloc(Math.round(s * RATE) * 2);
  const trozos = [silencio(PAUSA_INICIO)];
  let t = PAUSA_INICIO;
  const linea = { escenas: [] };
  const srt = [];
  guion.escenas.forEach((e, i) => {
    const L = { ini: t, beats: [] };
    e.beats.forEach((b, j) => {
      const buf = PREVIA ? silencio(3.5) : pcm(trabajos.find(x => x.i === i && x.j === j).wav);
      const d = buf.length / 2 / RATE;
      L.beats.push({ ini: t, fin: t + d });
      srt.push({ ini: t, fin: t + d, texto: limpio(b.texto) });
      trozos.push(buf); t += d;
      const pausa = (b.pausa ?? PAUSA_FRASE);
      trozos.push(silencio(pausa)); t += pausa;
    });
    const extra = Math.max(PAUSA_ESCENA, (e.minimo || 0) - (t - L.ini));
    trozos.push(silencio(extra)); t += extra;
    L.fin = t; linea.escenas.push(L);
  });
  const total = t;
  const audioRaw = path.join(TRABAJO, "audio.raw");
  fs.writeFileSync(audioRaw, Buffer.concat(trozos));
  console.log(`   duración: ${Math.floor(total / 60)} min ${Math.round(total % 60)} s`);

  const fmt = s => { const ms = Math.round(s * 1000); const h = Math.floor(ms / 3600000), m = Math.floor(ms / 60000) % 60, ss = Math.floor(ms / 1000) % 60; return `${String(h).padStart(2, "0")}:${String(m).padStart(2, "0")}:${String(ss).padStart(2, "0")},${String(ms % 1000).padStart(3, "0")}`; };
  fs.writeFileSync(SALIDA.replace(/\.mp4$/, ".srt"), srt.map((s, k) => `${k + 1}\n${fmt(s.ini)} --> ${fmt(s.fin)}\n${s.texto}\n`).join("\n"));

  console.log("3) Fotogramas");
  const nav = await chromium.launch({ executablePath: fs.existsSync("/opt/pw-browsers/chromium") ? "/opt/pw-browsers/chromium" : undefined, args: ["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"] });
  const pag = await nav.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  await pag.goto("file://" + path.join(AQUI, "escena.html"));
  await pag.evaluate(([g, l]) => window.inicia(g, l), [guion, linea]);
  await pag.waitForTimeout(300);

  if (PREVIA) { // una imagen al final de cada escena, en una hoja
    const dir = path.join(TRABAJO, "previa"); fs.mkdirSync(dir, { recursive: true });
    for (const [i, L] of linea.escenas.entries()) {
      await pag.evaluate(tt => window.situa(tt), L.fin - 0.5);
      await pag.screenshot({ path: path.join(dir, `e${String(i).padStart(2, "0")}.png`) });
    }
    run("ffmpeg", ["-v", "error", "-y", "-pattern_type", "glob", "-i", path.join(dir, "e*.png"), "-vf", "scale=640:360,tile=2x" + Math.ceil(linea.escenas.length / 2), path.join(TRABAJO, "previa.png")]);
    await nav.close(); console.log("Previa: " + path.join(TRABAJO, "previa.png")); return;
  }
  const ff = spawn("ffmpeg", ["-v", "error", "-y",
    "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
    "-f", "s16le", "-ar", String(RATE), "-ac", "1", "-i", audioRaw,
    "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-r", String(FPS),
    "-c:a", "aac", "-b:a", "160k", "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", "-movflags", "+faststart", SALIDA],
    { stdio: ["pipe", "inherit", "inherit"] });
  const N = Math.ceil(total * FPS);
  const t0 = Date.now();
  for (let f = 0; f < N; f++) {
    await pag.evaluate(tt => window.situa(tt), f / FPS);
    const img = await pag.screenshot({ type: "jpeg", quality: 92 });
    if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once("drain", r));
    if (f % (FPS * 20) === 0 && f) {
      const v = f / ((Date.now() - t0) / 1000);
      process.stdout.write(`   ${Math.round(100 * f / N)} %  (${v.toFixed(1)} fps, quedan ~${Math.round((N - f) / v / 60)} min)\n`);
    }
  }
  ff.stdin.end();
  await new Promise(r => ff.on("close", r));
  await nav.close();
  console.log(`4) Listo: ${SALIDA}`);
}
main().catch(e => { console.error(e); process.exit(1); });
