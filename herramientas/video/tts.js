// Motores de voz. Todos reciben texto en español y dejan un .wav.
//   kokoro  (por defecto): local, voces em_alex / ef_dora / em_santa. Sin cuenta.
//   gemini : API de Gemini TTS (familia de voces de NotebookLM). Necesita la clave guardada en el entorno.
//   piper  : local, más robótica; solo de reserva.
"use strict";
const fs = require("fs"), path = require("path"), os = require("os");
const { spawnSync } = require("child_process");
const AQUI = __dirname;

// Pronunciación: siglas que los sintetizadores leen mal. Se aplica a lo que se LEE, no a lo que se ve.
const PRONUNCIA = [
  [/\bJAK[- ]STAT\b/g, "yak estat"], [/\bJAK(\d)\b/g, "yak $1"], [/\bJAKs?\b/g, "yak"], [/\bSTAT(\d)\b/g, "estat $1"], [/\bSTATs?\b/g, "estat"],
  [/\bTYK2\b/g, "tic dos"], [/\bNF[- ]?κB\b|\bNF-kappa-B\b|\bNF-kB\b/gi, "ene efe kapa be"],
  [/\bIL-(\d+)R([αβ\d]*)\b/g, "receptor de interleucina $1 $2"], [/\bIL-(\d+)\b/g, "interleucina $1"],
  [/\bIL-1Ra\b/g, "antagonista del receptor de interleucina 1"],
  [/\bIFN-γ\b|\bIFN-gamma\b/g, "interferón gamma"], [/\bIFN-α\/β\b/g, "interferón alfa y beta"], [/\bIFN-λ\b/g, "interferón lambda"], [/\bIFN\b/g, "interferón"],
  [/\bTNFR(\d)\b/g, "te ene efe erre $1"], [/\bTNF-α\b/g, "te ene efe alfa"], [/\bTNF\b/g, "te ene efe"],
  [/\bTGF-β\b/g, "te ge efe beta"], [/\bCD(\d+)L\b/g, "cedé $1 ligando"], [/\bCD(\d+)\b/g, "cedé $1"],
  [/\bCXCL(\d+)\b/g, "cexecele $1"], [/\bCXCR(\d+)\b/g, "cexequeerre $1"], [/\bCCL(\d+)\b/g, "cecele $1"], [/\bCCR(\d+)\b/g, "cecerre $1"],
  [/\bMyD88\b/g, "mai de ochenta y ocho"], [/\bIRAK(\d*)\b/g, "irak $1"], [/\bTRAF(\d*)\b/g, "traf $1"], [/\bTAK1\b/g, "tak uno"],
  [/\bNLRP3\b/g, "ene ele erre pe tres"], [/\bASC\b/g, "a ese ce"], [/\bFasL\b/g, "fas ligando"], [/\bFADD\b/g, "fad"], [/\bDISC\b/g, "disc"],
  [/\bSH2\b/g, "ese hache dos"], [/\bWSXWS\b/g, "uve doble, ese, equis, uve doble, ese"], [/\bSOCS(\d*)\b/g, "socs $1"],
  [/\bMHC-I\b/g, "eme hache ce de clase uno"], [/\bMHC-II\b/g, "eme hache ce de clase dos"], [/\bMHC\b/g, "eme hache ce"],
  [/\bTCR\b/g, "te ce erre"], [/\bPRR\b/g, "pe erre erre"], [/\bTLR\b/g, "te ele erre"], [/\bPAMP\b/g, "pamp"], [/\bDAMP\b/g, "damp"],
  [/\bTreg\b/g, "te reguladores"], [/\bTh(\d+)\b/g, "te hache $1"], [/\bTh\b/g, "te hache"], [/\bTfh\b/g, "te hache folicular"],
  [/\bNK\b/g, "ene ka"], [/\bX-SCID\b/g, "equis escid"], [/\bγc\b/g, "gamma común"], [/\bkDa\b/g, "kilodalton"],
  [/\bγ\b/g, "gamma"], [/\bβ\b/g, "beta"], [/\bα\b/g, "alfa"], [/\bκ\b/g, "kapa"], [/→/g, ", da lugar a, "],
];
function paraLeer(t) { let s = t; for (const [re, r] of PRONUNCIA) s = s.replace(re, r); return s.replace(/\s+/g, " ").trim(); }

const MODELOS = path.join(AQUI, "modelos");
function asegurarKokoro() {
  fs.mkdirSync(MODELOS, { recursive: true });
  for (const f of ["kokoro-v1.0.onnx", "voices-v1.0.bin"]) {
    const p = path.join(MODELOS, f);
    if (!fs.existsSync(p)) spawnSync("curl", ["-sL", "-m", "900", "-o", p, `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/${f}`], { stdio: "inherit" });
  }
  if (spawnSync("python3", ["-c", "import kokoro_onnx, soundfile"]).status !== 0)
    spawnSync("pip", ["install", "-q", "kokoro-onnx", "soundfile"], { stdio: "inherit" });
}

async function lote(trabajos, voz) {
  const motor = (voz && voz.motor) || "kokoro";
  const pendientes = trabajos.filter(t => !fs.existsSync(t.wav));
  if (!pendientes.length) return;
  if (motor === "kokoro") {
    asegurarKokoro();
    const entrada = JSON.stringify(pendientes.map(t => ({ texto: paraLeer(t.texto), wav: t.wav })));
    const r = spawnSync("python3", [path.join(AQUI, "tts_kokoro.py"), voz.voz || "em_alex", String(voz.velocidad || 1.0)],
      { input: entrada, encoding: "utf8", maxBuffer: 1 << 26, stdio: ["pipe", "inherit", "inherit"] });
    if (r.status !== 0) throw new Error("Kokoro falló");
  } else if (motor === "gemini") {
    for (const t of pendientes) gemini(paraLeer(t.texto), t.wav, voz);
  } else if (motor === "piper") {
    for (const t of pendientes) {
      const r = spawnSync("python3", ["-m", "piper", "-m", voz.modelo, "-f", t.wav, "--length-scale", String(1 / (voz.velocidad || 1))], { input: paraLeer(t.texto), encoding: "utf8" });
      if (r.status !== 0) throw new Error("Piper falló: " + r.stderr);
    }
  } else throw new Error("Motor de voz desconocido: " + motor);
}

// --- Gemini TTS (REST con curl para usar el proxy; la clave la añade el proxy) ---
let MODELO_GEMINI = null;
function modeloGemini(voz) {
  if (voz.modelo) return voz.modelo;
  if (MODELO_GEMINI) return MODELO_GEMINI;
  const r = spawnSync("curl", ["-s", "-m", "60", "https://generativelanguage.googleapis.com/v1beta/models?pageSize=1000"], { encoding: "utf8" });
  const nombres = (JSON.parse(r.stdout || "{}").models || []).map(m => m.name.replace("models/", "")).filter(n => /tts/i.test(n));
  if (!nombres.length) throw new Error("No hay modelos TTS de Gemini accesibles (¿falta la clave?). Respuesta: " + (r.stdout || "").slice(0, 300));
  nombres.sort((a, b) => (/pro/.test(b) - /pro/.test(a)) || b.localeCompare(a));
  return (MODELO_GEMINI = nombres[0]);
}
function gemini(texto, wav, voz) {
  const estilo = voz.estilo || "Lee en español de España, como un divulgador cercano y con energía que explica a estudiantes universitarios, con entonación natural y ritmo ágil";
  const cuerpo = {
    contents: [{ parts: [{ text: `${estilo}:\n${texto}` }] }],
    generationConfig: { responseModalities: ["AUDIO"], speechConfig: { voiceConfig: { prebuiltVoiceConfig: { voiceName: voz.voz || "Charon" } } } },
  };
  const tmp = path.join(os.tmpdir(), "gem_" + process.pid + ".json");
  fs.writeFileSync(tmp, JSON.stringify(cuerpo));
  for (let intento = 0; intento < 5; intento++) {
    const r = spawnSync("curl", ["-s", "-m", "180", "-H", "Content-Type: application/json", "-d", "@" + tmp,
      `https://generativelanguage.googleapis.com/v1beta/models/${modeloGemini(voz)}:generateContent`], { encoding: "utf8", maxBuffer: 1 << 28 });
    let j = {}; try { j = JSON.parse(r.stdout); } catch (_) {}
    const parte = j.candidates && j.candidates[0].content.parts.find(p => p.inlineData);
    if (parte) {
      const raw = wav + ".raw"; fs.writeFileSync(raw, Buffer.from(parte.inlineData.data, "base64"));
      spawnSync("ffmpeg", ["-v", "error", "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", raw, wav]); fs.unlinkSync(raw);
      return;
    }
    const espera = 5 * (intento + 1);
    process.stderr.write(`  Gemini sin audio (${(r.stdout || "").slice(0, 160)}…), reintento en ${espera}s\n`);
    spawnSync("sleep", [String(espera)]);
  }
  throw new Error("Gemini TTS no devolvió audio");
}

module.exports = { lote, paraLeer };
