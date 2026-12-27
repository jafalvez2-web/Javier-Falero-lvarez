// SDS-PAGE realista: (1) el gel tal como se ve; (2) qué le hace el SDS a la proteína; (3) dentro del gel
module.exports = {
d_gel: { w: 1150, h: 1000, font: 29, build: function (T, S, H) {
  const gw = 5.0, gh = 6.0;
  H.box([0, 0, 0.16], [gw + 0.6, gh + 0.8, 0.06], '#fff', { material: H.glass('#eaf4ff', 0.22) });
  H.box([0, -0.1, 0.0], [gw + 0.6, gh + 0.6, 0.06], '#fff', { material: H.glass('#eaf4ff', 0.3) });
  H.box([0, -0.3, 0.08], [gw, gh - 0.4, 0.1], '#dfe9f2', { transparent: true, opacity: 0.55, roughness: 0.3 });
  const lanes = 6, lw = 0.6, gap = (gw - lanes * lw) / (lanes + 1);
  const xL = i => -gw / 2 + gap + lw / 2 + i * (lw + gap);
  for (let i = 0; i < lanes; i++) { H.box([xL(i), gh / 2 - 0.55, 0.09], [lw, 0.35, 0.11], '#f7fbff', { transparent: true, opacity: 0.9 }); }
  const band = (i, y, a) => H.box([xL(i), y, 0.14], [lw * 0.95, 0.09, 0.02], '#1e3fa8', { transparent: true, opacity: a, roughness: 0.8 });
  // marcador (carril 0): bandas de masa conocida
  const mk = [[250, 2.0], [130, 1.35], [70, 0.6], [40, -0.2], [25, -1.0], [15, -1.9], [10, -2.5]];
  for (const [m, y] of mk) { band(0, y, 0.85); H.txt(String(m), [-gw / 2 - 0.55, y, 0.2], 0.28, '#222', { bold: false }); }
  // muestras
  band(1, 0.95, 0.9); band(2, 0.95, 0.9); band(2, -1.4, 0.7); band(3, -0.55, 0.95); band(4, 0.6, 0.5); band(4, -0.55, 0.9); band(4, -2.1, 0.4); band(5, 1.6, 0.8);
  H.box([0, gh / 2 + 0.55, 0.1], [gw + 0.8, 0.22, 0.4], '#222'); H.txt('−', [gw / 2 + 0.65, gh / 2 + 0.55, 0.3], 0.6, '#1f3fd1');
  H.box([0, -gh / 2 - 0.5, 0.1], [gw + 0.8, 0.22, 0.4], '#c81e1e'); H.txt('+', [gw / 2 + 0.65, -gh / 2 - 0.5, 0.3], 0.6, '#c81e1e');
  H.arrow([gw / 2 + 0.8, 1.6, 0.1], [gw / 2 + 0.8, -1.6, 0.1], 0.04, '#c81e1e');
  return { cam: [1.2, 0.4, 14.6], target: [0.2, -0.2, 0], fov: 40, labels: [
    { at: [xL(2), gh / 2 - 0.5, 0.15], t: '<b>pocillos</b>: aquí se carga cada muestra', dx: 43, dy: -188, w: 200 },
    { at: [-gw / 2 - 0.55, 2.5, 0.2], t: '<b>marcador</b> (kDa): proteínas de masa conocida', dx: -150, dy: -60, w: 240 },
    { at: [xL(3) + 0.3, -0.55, 0.15], t: '<b>banda</b> (azul de Coomassie): cada una es un tipo de cadena', dx: 420, dy: 200, w: 250 },
    { at: [gw / 2 + 0.8, 0, 0.1], t: 'las proteínas bajan hacia el <b>+</b>', dx: 140, dy: -182, w: 220 },
    { at: [0.4, -2.9, 0.2], t: 'gel entre dos <b>cristales</b>', dx: 0, dy: 140, w: 300 },
  ] };
} },
d_sds: { w: 1000, h: 520, font: 21, build: function (T, S, H) {
  // proteína plegada (hélices) a la izquierda
  H.helix([-6.2, -0.7, 0], [-6.2, 0.9, 0], 0.22, '#e8202a'); H.helix([-5.5, 0.9, 0.2], [-5.5, -0.7, 0.2], 0.22, '#e8202a');
  H.helix([-4.8, -0.7, 0], [-4.8, 0.9, 0], 0.22, '#e8202a');
  H.tube([[-6.2, 0.9, 0], [-5.85, 1.3, 0.1], [-5.5, 0.9, 0.2]], 0.07, '#888'); H.tube([[-5.5, -0.7, 0.2], [-5.15, -1.1, 0.1], [-4.8, -0.7, 0]], 0.07, '#888');
  H.arrow([-3.9, 0.1, 0], [-2.7, 0.1, 0], 0.05, '#444');
  // cadena desplegada recubierta de SDS: muchas moléculas pegadas por su cola
  const pts = []; for (let i = 0; i <= 60; i++) pts.push([-2.2 + i * 0.12, 0.1 + 0.15 * Math.sin(i * 0.6), 0.12 * Math.cos(i * 0.5)]);
  H.tube(pts, 0.07, '#e8202a');
  const r = H.rnd;
  for (let i = 0; i < 60; i += 1) { const [x, y, z] = pts[i]; const a = r() * 6.283; const d = [0, Math.cos(a), Math.sin(a)];
    const tip = [x + (r() - .5) * 0.1, y + d[1] * 0.42, z + d[2] * 0.42];
    H.cyl([x, y + d[1] * 0.07, z + d[2] * 0.07], tip, 0.022, '#e9c34e'); H.sphere([tip[0], tip[1] + d[1] * 0.06, tip[2] + d[2] * 0.06], 0.075, '#1f5fd1'); }
  return { cam: [-0.6, 0.6, 9.2], target: [-1.2, 0.1, 0], fov: 46, labels: [
    { at: [-5.5, -1.0, 0.2], t: 'proteína <b>plegada</b>', dx: 0, dy: 70, w: 170 },
    { at: [-3.3, 0.1, 0], t: '<b>SDS + calor</b> (+ DTT, que rompe los S–S)', dx: 0, dy: -95, w: 210 },
    { at: [2.2, 0.55, 0.3], t: 'cadena <b>desplegada</b> y forrada de SDS: cola apolar (amarillo) pegada a la cadena, cabeza <b>negativa</b> (azul) hacia fuera', dx: 30, dy: -130, w: 380 },
    { at: [0.6, -0.35, 0], t: '≈ 1 SDS por cada 2 aminoácidos → <b>carga negativa proporcional a la longitud</b>', dx: 30, dy: 110, w: 380 },
  ] };
} },
d_mesh: { w: 1400, h: 1000, font: 29, build: function (T, S, H) {
  const r = H.rnd;
  // malla de poliacrilamida: cadenas largas casi rectas + puentes (bisacrilamida)
  const chains = [];
  for (let i = 0; i < 46; i++) { const y = -3 + r() * 6, z = -1.8 + r() * 3.6, pts = [];
    for (let k = 0; k <= 8; k++) pts.push([-5 + k * 1.25, y + (r() - .5) * 0.6, z + (r() - .5) * 0.6]); chains.push(pts); H.tube(pts, 0.035, '#9fb4c7', { seg: 60 }); }
  for (let i = 0; i < 70; i++) { const a = chains[Math.floor(r() * chains.length)], b = chains[Math.floor(r() * chains.length)]; const k = 1 + Math.floor(r() * 7);
    const p = a[k], q = b[k]; if (Math.hypot(p[1] - q[1], p[2] - q[2]) < 1.6) H.cyl(p, q, 0.03, '#7f97ad'); }
  // varilla larga (proteína grande con SDS) enredada
  const rod = (pts, c) => { H.tube(pts, 0.11, c); for (let i = 0; i < pts.length - 1; i++) { const m = pts[i]; H.sphere([m[0], m[1] + 0.17, m[2]], 0.06, '#1f5fd1'); } };
  rod([[-3.6, 2.1, 0.8], [-2.6, 1.8, 0.9], [-1.7, 2.2, 1.0], [-0.8, 1.7, 0.9], [0.1, 2.0, 1.0]], '#e8202a');
  rod([[1.6, -1.6, 1.0], [2.2, -1.8, 1.1]], '#e8202a');
  H.arrow([2.6, -1.9, 1.1], [3.6, -2.3, 1.1], 0.04, '#c81e1e');
  return { cam: [0, 0.6, 14.6], target: [0, 0, 0], fov: 46, labels: [
    { at: [-4.2, -2.4, 0], t: '<b>malla de poliacrilamida</b>: cadenas largas unidas por puentes. Más % de acrilamida → huecos más pequeños', dx: 137, dy: 165, w: 560 },
    { at: [-1.7, 2.3, 1.0], t: 'cadena <b>larga</b> (proteína grande): se enreda → <b>avanza poco</b>', dx: 60, dy: -180, w: 380, c: '#c01818' },
    { at: [1.9, -1.7, 1.0], t: 'cadena <b>corta</b>: se cuela por los huecos → <b>llega lejos</b>', dx: 416, dy: 0, w: 220, c: '#c01818' },
  ] };
} },
};
