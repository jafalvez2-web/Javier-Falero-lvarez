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

// Apartados (como en los apuntes de Javier): "apartado" en una escena o en una frase, p. ej. "3.3 Las integrinas: el anclaje".
// Al cambiar de apartado: la voz lo anuncia («Punto 3 punto 3. Las integrinas…»), sale un cartel grande y se actualiza la «miga» de arriba.
(function apartados() {
  let apt = null, tema = guion.tema || "";
  guion.escenas.forEach(e => {
    if (e.tema) tema = e.tema;
    e.beats.forEach((b, j) => {
      const a = b.apartado || (j === 0 ? e.apartado : null);
      if (a && a !== apt) {
        apt = a;
        if (e.tipo !== "seccion") {
          const [num, ...resto] = a.split(" ");
          b._banner = { num, titulo: resto.join(" ") };
          if (guion.anunciar) { // anuncio literal opcional (a Javier no le gusta: por defecto, transiciones escritas en el guion)
            const dicho = num.replace(/\./g, " punto ");
            b.lee = `Punto ${dicho}. ${resto.join(" ").replace(/:.*/, "")}. ` + (b.lee || b.texto);
          }
        }
      }
      b._miga = [tema, apt].filter(Boolean).join(" · ");
    });
  });
})();

const run = (cmd, a, o = {}) => { const r = spawnSync(cmd, a, { encoding: "utf8", maxBuffer: 1 << 28, ...o }); if (r.status !== 0) throw new Error(`${cmd} falló: ${r.stderr || r.stdout}`); return r.stdout; };
const tts = require("./tts.js");

// Texto que se lee: sin marcas de formato
const limpio = s => s.replace(/\*\*/g, "").replace(/\s*\|\s*/g, " ").replace(/\[(?:verde|morado|naranja|rojo|azul)\]|\[\/\]/g, "");

async function vocesEscena(voz) { // edge: una escena de un tirón, con tiempos por frase
  const trabajos = guion.escenas.map((e, i) => {
    const PROFE = voz.motor === "profe";
    const beats = e.beats.map(b => PROFE ? tts.paraLeer((b.lee || b.texto).replace(/\[(?:verde|morado|naranja|rojo|azul)\]|\[\/\]/g, "")) : tts.paraLeer(limpio(b.lee || b.texto)));
    const h = crypto.createHash("sha1").update(JSON.stringify([voz, beats])).digest("hex").slice(0, 16);
    return { i, beats, mp3: path.join(TRABAJO, "voz", h + ".mp3"), json: path.join(TRABAJO, "voz", h + ".json") };
  });
  const pend = trabajos.filter(t => !fs.existsSync(t.json));
  console.log(`   ${trabajos.length} escenas (${pend.length} nuevas, el resto en caché)`);
  if (pend.length) {
    if (spawnSync("python3", ["-c", "import edge_tts"]).status !== 0) spawnSync("pip", ["install", "-q", "edge-tts"], { stdio: "inherit" });
    const r = spawnSync("python3", [path.join(AQUI, voz.motor === "profe" ? "tts_profe.py" : "tts_edge.py"), voz.voz || "es-ES-AlvaroNeural", voz.velocidad || "+5%"],
      { input: JSON.stringify(pend), encoding: "utf8", stdio: ["pipe", "inherit", "inherit"], env: { ...process.env, SSL_CERT_FILE: process.env.SSL_CERT_FILE || "/root/.ccr/ca-bundle.crt" } });
    if (r.status !== 0) throw new Error("La voz (edge) falló");
  }
  return trabajos.map(t => ({ ...t, tiempos: JSON.parse(fs.readFileSync(t.json, "utf8")).beats }));
}

async function voces() {
  const voz = guion.voz || { motor: "edge", voz: "es-ES-AlvaroNeural", velocidad: "+5%" };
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
  const POR_ESCENA = !PREVIA && ["edge", "profe"].includes((guion.voz || {}).motor);
  const trabajos = PREVIA ? [] : POR_ESCENA ? await vocesEscena(guion.voz) : await voces();

  console.log("2) Línea temporal y audio");
  const silencio = s => Buffer.alloc(Math.round(s * RATE) * 2);
  const trozos = [silencio(PAUSA_INICIO)];
  let t = PAUSA_INICIO;
  const linea = { escenas: [] };
  const srt = [];
  guion.escenas.forEach((e, i) => {
    const L = { ini: t, beats: [] };
    if (POR_ESCENA) { // audio continuo de la escena; las frases se colocan con sus marcas de tiempo
      const T = trabajos[i], buf = pcm(T.mp3), d = buf.length / 2 / RATE;
      e.beats.forEach((b, j) => {
        const [a, z] = T.tiempos[j] || [0, d];
        L.beats.push({ ini: t + a, fin: t + Math.max(z, a + 0.3) });
        srt.push({ ini: t + a, fin: t + z, texto: limpio(b.texto) });
      });
      trozos.push(buf); t += d;
      const extra = Math.max(PAUSA_ESCENA, (e.minimo || 0) - (t - L.ini));
      trozos.push(silencio(extra)); t += extra;
      L.fin = t; linea.escenas.push(L); return;
    }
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
  await nav.close();
  // Fotogramas EN PARALELO: cada hilo abre su navegador y fabrica un tramo de vídeo; al final se unen.
  const N = Math.ceil(total * FPS);
  const H = Math.max(1, +opt("--hilos", guion.hilos || require("os").cpus().length));
  const CRF = String(opt("--crf", guion.crf || 25));
  const t0 = Date.now(); let hechos = 0, ultimo = 0;
  async function tramo(k) {
    const a = Math.floor(k * N / H), b = Math.floor((k + 1) * N / H);
    const seg = path.join(TRABAJO, `tramo_${k}.mp4`);
    const nv = await chromium.launch({ executablePath: fs.existsSync("/opt/pw-browsers/chromium") ? "/opt/pw-browsers/chromium" : undefined, args: ["--no-sandbox", "--disable-gpu", "--font-render-hinting=none"] });
    const pg = await nv.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
    await pg.goto("file://" + path.join(AQUI, "escena.html"));
    await pg.evaluate(([g, l]) => window.inicia(g, l), [guion, linea]);
    await pg.waitForTimeout(300);
    const ff = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-framerate", String(FPS), "-c:v", "mjpeg", "-i", "-",
      "-c:v", "libx264", "-preset", "veryfast", "-tune", "animation", "-crf", CRF, "-pix_fmt", "yuv420p", "-r", String(FPS), "-threads", "1", seg],
      { stdio: ["pipe", "inherit", "inherit"] });
    for (let f = a; f < b; f++) {
      await pg.evaluate(tt => window.situa(tt), f / FPS);
      const img = await pg.screenshot({ type: "jpeg", quality: 90 });
      if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once("drain", r));
      hechos++;
      if (hechos - ultimo >= FPS * 30) {
        ultimo = hechos; const v = hechos / ((Date.now() - t0) / 1000);
        process.stdout.write(`   ${Math.round(100 * hechos / N)} %  (${v.toFixed(0)} fps con ${H} hilos, quedan ~${Math.round((N - hechos) / v / 60)} min)\n`);
      }
    }
    ff.stdin.end(); await new Promise(r => ff.on("close", r)); await nv.close();
    return seg;
  }
  const tramos = await Promise.all([...Array(H).keys()].map(tramo));
  const lista = path.join(TRABAJO, "tramos.txt");
  fs.writeFileSync(lista, tramos.map(s => `file '${s}'`).join("\n"));
  run("ffmpeg", ["-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista,
    "-f", "s16le", "-ar", String(RATE), "-ac", "1", "-i", audioRaw,
    "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", "-af", "loudnorm=I=-16:TP=-1.5", "-shortest", "-movflags", "+faststart", SALIDA]);
  tramos.forEach(s => fs.unlinkSync(s));
  console.log(`   fotogramas en ${Math.round((Date.now() - t0) / 60000)} min`);
  console.log(`4) Listo: ${SALIDA}`);
}
main().catch(e => { console.error(e); process.exit(1); });
