// Escenas 3D de procesos del Tema 2 (control de calidad). Render: node scene3d.js esc_T02.js outdir
module.exports = {

// ---------- SEC: columna + bola porosa ampliada ----------
x_sec: { w: 1150, h: 700, build: function (T, S, H) {
  // columna de vidrio
  H.cyl([-3, -3.2, 0], [-3, 3.2, 0], 1.25, '#cfe8ff', { material: H.glass('#cfe8ff', 0.16), open: true });
  H.cyl([-3, 3.2, 0], [-3, 3.6, 0], 0.35, '#888'); H.cyl([-3, -3.6, 0], [-3, -3.2, 0], 0.35, '#888');
  // bolas de resina empaquetadas
  const r = H.rnd;
  for (let i = 0; i < 70; i++) { const a = r() * 6.283, rr = Math.sqrt(r()) * 1.0, y = -2.9 + r() * 5.8;
    H.sphere([-3 + rr * Math.cos(a), y, rr * Math.sin(a)], 0.24, '#e9d9b0', { roughness: 0.8 }); }
  // proteinas: grandes abajo (ya avanzadas), pequeñas arriba (retrasadas)
  for (let i = 0; i < 7; i++) H.sphere([-3 + (r() - .5) * 1.4, -2.2 + r() * 0.9, (r() - .5) * 1.2], 0.17, '#e8202a');
  for (let i = 0; i < 10; i++) H.sphere([-3 + (r() - .5) * 1.4, 1.2 + r() * 1.0, (r() - .5) * 1.2], 0.08, '#18a07a');
  H.arrow([-4.7, 3.0, 0], [-4.7, -3.0, 0], 0.05, '#1f6fd1');
  // bola porosa ampliada
  const C = [2.3, 0.3, 0];
  H.sphere(C, 2.2, '#e9d9b0', { material: new T.MeshStandardMaterial({ color: '#e9d9b0', transparent: true, opacity: 0.38, roughness: 0.9, depthWrite: false }) });
  // poros: túneles
  const pores = [[[0.6, 1.4, 0.5], [2.1, 0.6, 0.3]], [[0.4, -0.6, 0.6], [1.9, -0.2, 0.2]], [[1.8, 2.3, 0.4], [2.4, 0.9, 0.1]], [[4.3, -0.3, 0.4], [2.9, 0.1, 0.2]], [[2.6, -1.8, 0.6], [2.4, -0.5, 0.1]]];
  for (const [a, b] of pores) H.cyl(a, b, 0.22, '#b08a4a', { material: H.glass('#a07a3a', 0.35) });
  // proteinas pequeñas dentro de los poros
  H.sphere([1.3, 1.05, 0.4], 0.12, '#18a07a'); H.sphere([1.2, -0.4, 0.4], 0.12, '#18a07a'); H.sphere([3.5, -0.15, 0.3], 0.12, '#18a07a');
  // proteína grande que rodea la bola
  H.sphere([-0.4, 2.5, 0.6], 0.42, '#e8202a');
  H.tube([[-0.9, 3.2, 0.6], [-0.4, 2.5, 0.6], [0.0, 0.3, 1.4], [0.6, -2.0, 1.2], [1.6, -3.0, 0.6]], 0.04, '#e8202a');
  H.tube([[0.2, 2.2, 0.8], [0.9, 1.6, 0.6], [1.3, 1.05, 0.4], [1.0, 0.2, 0.6], [1.2, -0.4, 0.4], [0.9, -1.2, 0.9], [1.7, -2.4, 0.8]], 0.035, '#18a07a');
  return { cam: [0, 0.4, 13.5], target: [0, 0.2, 0], fov: 38, title: 'Cromatografía de exclusión molecular (SEC)',
    labels: [
      { at: [-3, 3.3, 0], t: 'columna rellena de <b>bolas porosas</b> (resina)', dx: -10, dy: -40 },
      { at: [-4.7, 0, 0], t: '<b>flujo</b> de tampón', dx: -60, dy: 0, w: 90 },
      { at: [-3.4, -2.0, 0.4], t: '<b>grandes</b>: van por fuera de las bolas → recorren menos volumen → <b>salen antes</b>', dx: -40, dy: 95, w: 260, c: '#c01818' },
      { at: [-3.2, 1.8, 0.4], t: '<b>pequeñas</b>: se meten en los poros → recorren más volumen → <b>salen después</b>', dx: -200, dy: 40, w: 220, c: '#0f7a5b' },
      { at: [-0.4, 2.9, 0.6], t: 'proteína grande: <b>no cabe</b> en los poros, rodea la bola', dx: 40, dy: -60, w: 230, c: '#c01818' },
      { at: [1.3, 1.05, 0.4], t: 'proteína pequeña <b>dentro de un poro</b>', dx: 210, dy: -110, w: 180, c: '#0f7a5b' },
      { at: [3.8, -1.2, 0.3], t: '<b>una bola ampliada</b>: está llena de túneles', dx: 120, dy: 70, w: 190 },
    ] };
} },

// ---------- ESI: electrospray ----------
x_esi: { w: 1200, h: 620, build: function (T, S, H) {
  H.cyl([-7, 0, 0], [-4.2, 0, 0], 0.22, '#b8bcc4', { metalness: 0.7, roughness: 0.3 });
  H.cone([-4.2, 0, 0], [-3.7, 0, 0], 0.22, '#b8bcc4', { metalness: 0.7, roughness: 0.3 });
  // cono de Taylor
  H.cone([-3.75, 0, 0], [-2.95, 0, 0], 0.2, '#6fb7ff', { material: new T.MeshStandardMaterial({ color: '#6fb7ff', transparent: true, opacity: 0.75 }) });
  const drop = (p, r, n) => { H.sphere(p, r, '#6fb7ff', { material: new T.MeshStandardMaterial({ color: '#6fb7ff', transparent: true, opacity: 0.55, depthWrite: false }) });
    for (let i = 0; i < n; i++) { const a = i / n * 6.283; H.txt('+', [p[0] + r * 0.75 * Math.cos(a), p[1] + r * 0.75 * Math.sin(a), p[2] + r * 0.3], r * 0.55, '#d01010'); }
    H.sphere(p, r * 0.35, '#7a3fc0'); };
  drop([-2.3, 0, 0], 0.48, 8);   // gota grande, pocas cargas por superficie
  drop([-0.6, 0.15, 0], 0.32, 8); // gota encogida (misma carga, menos superficie)
  // fisión de Coulomb
  H.sphere([1.05, 0.2, 0], 0.22, '#6fb7ff', { material: new T.MeshStandardMaterial({ color: '#6fb7ff', transparent: true, opacity: 0.5 }) });
  for (const [dx, dy] of [[0.55, 0.55], [0.7, -0.35], [0.1, 0.75], [0.25, -0.7]]) { H.sphere([1.05 + dx, 0.2 + dy, 0], 0.09, '#6fb7ff'); H.txt('+', [1.05 + dx, 0.2 + dy, 0.12], 0.2, '#d01010'); }
  // iones libres multicargados
  const ion = (p, z) => { H.blob(p, 0.3, '#7a3fc0', { bump: 0.18, seed: p[0] }); for (let i = 0; i < z; i++) { const a = i / z * 6.283; H.txt('+', [p[0] + 0.38 * Math.cos(a), p[1] + 0.38 * Math.sin(a), 0.25], 0.26, '#d01010'); } };
  ion([3.3, 0.35, 0], 7); ion([4.6, -0.35, 0], 9);
  // entrada al espectrómetro
  H.box([6.2, 0, 0], [0.15, 3, 2], '#9aa0aa', { metalness: 0.5 }); H.cyl([5.9, 0, 0], [6.5, 0, 0], 0.18, '#333');
  H.txt('+ kV', [-5.6, 0.8, 0], 0.7, '#d01010', { bold: true });
  H.arrow([-2.3, 1.05, 0], [-0.6, 1.05, 0], 0.03, '#555'); H.arrow([2.2, 1.3, 0], [4.0, 1.3, 0], 0.03, '#555');
  return { cam: [0, 0.5, 11.5], target: [-0.3, 0.1, 0], fov: 40, title: 'Electrospray (ESI): de la gota al ion con muchas cargas',
    labels: [
      { at: [-5.5, -0.2, 0], t: '<span class="num">1</span>aguja con <b>alto voltaje</b> por donde sale la disolución', dx: 0, dy: 95, w: 230 },
      { at: [-3.3, -0.15, 0], t: '<span class="num">2</span><b>cono de Taylor</b>: el campo estira el líquido y lo rompe en gotas cargadas', dx: 60, dy: 150, w: 240 },
      { at: [-2.3, 0.45, 0], t: '<span class="num">3</span>gota con la proteína (morado) y cargas + en la superficie', dx: -70, dy: -120, w: 220 },
      { at: [-0.6, 0.45, 0], t: '<span class="num">4</span>el disolvente se <b>evapora</b>: la gota encoge, las cargas se aprietan', dx: 120, dy: -125, w: 230 },
      { at: [1.4, -0.4, 0], t: '<span class="num">5</span>repulsión > tensión superficial: la gota <b>explota</b> en gotitas (fisión de Coulomb)', dx: 40, dy: 130, w: 250 },
      { at: [4.6, 0.05, 0], t: '<span class="num">6</span>ion de proteína libre con <b>muchas cargas</b>: [M+zH]<sup>z+</sup>', dx: 80, dy: -150, w: 210 },
      { at: [6.2, -1.3, 0], t: 'entrada al espectrómetro', dx: -20, dy: 60, w: 140 },
    ] };
} },


// ---------- SDS-PAGE ----------
x_sds: { w: 1200, h: 660, build: function (T, S, H) {
  // 1) proteína plegada (hélices)
  H.helix([-7.2, -0.6, 0], [-7.2, 0.9, 0], 0.22, '#e8202a'); H.helix([-6.4, 0.9, 0.2], [-6.4, -0.6, 0.2], 0.22, '#e8202a');
  H.tube([[-7.2, 0.9, 0], [-6.8, 1.3, 0.1], [-6.4, 0.9, 0.2]], 0.07, '#999'); H.tube([[-6.4, -0.6, 0.2], [-6.2, -1.1, 0.4], [-5.9, -0.7, 0.3]], 0.07, '#999');
  H.arrow([-5.2, 0.2, 0], [-4.0, 0.2, 0], 0.05, '#444'); H.txt('SDS + calor (+ DTT)', [-4.6, 0.8, 0], 0.32, '#333', { bold: false });
  // 2) cadena desplegada recubierta de SDS
  const pts = []; for (let i = 0; i <= 40; i++) pts.push([-3.4 + i * 0.1, 0.2 + 0.12 * Math.sin(i * 0.9), 0.1 * Math.cos(i * 0.7)]);
  H.tube(pts, 0.07, '#e8202a');
  for (let i = 0; i < 40; i += 2) { const [x, y, z] = pts[i]; const up = (i / 2) % 2 ? 1 : -1;
    H.cyl([x, y, z], [x, y + up * 0.42, z], 0.03, '#f2c14e'); H.sphere([x, y + up * 0.5, z], 0.09, '#1f6fd1'); H.txt('−', [x, y + up * 0.72, z + 0.1], 0.22, '#1f6fd1'); }
  H.arrow([1.0, 0.2, 0], [2.0, 0.2, 0], 0.05, '#444');
  // 3) gel: malla de cilindros
  const gx0 = 2.6, gx1 = 7.6;
  for (let i = 0; i <= 10; i++) { const x = gx0 + i * 0.5; H.cyl([x, -2.6, -0.6], [x, 2.6, -0.6], 0.025, '#9fb7c9'); }
  for (let j = 0; j <= 10; j++) { const y = -2.6 + j * 0.52; H.cyl([gx0, y, -0.6], [gx1, y, -0.6], 0.025, '#9fb7c9'); }
  H.box([5.1, 2.9, -0.6], [5.2, 0.25, 0.3], '#333'); H.txt('−', [5.1, 3.4, -0.6], 0.5, '#1f6fd1'); H.box([5.1, -2.9, -0.6], [5.2, 0.25, 0.3], '#d01010'); H.txt('+', [5.1, -3.45, -0.6], 0.5, '#d01010');
  // varillas: pequeña (avanza más), grande (se atasca arriba)
  H.cyl([3.6, 1.9, -0.3], [4.6, 1.6, -0.3], 0.07, '#e8202a'); H.cyl([5.8, -1.3, -0.3], [6.2, -1.45, -0.3], 0.07, '#e8202a');
  H.arrow([7.95, 2.2, -0.6], [7.95, -2.2, -0.6], 0.04, '#d01010');
  return { cam: [0, 0, 14.5], target: [0, 0, 0], fov: 40, title: 'SDS-PAGE: todas las proteínas igual de cargadas y estiradas → separa solo por tamaño',
    labels: [
      { at: [-6.8, -0.9, 0.2], t: '<span class="num">1</span>proteína <b>plegada</b>: forma y carga propias', dx: 0, dy: 110, w: 200 },
      { at: [-1.4, 0.6, 0], t: '<span class="num">2</span><b>SDS</b> (cola apolar amarilla + cabeza − azul) la <b>despliega</b> y la recubre: ≈ 1 SDS por cada 2 aminoácidos → carga − proporcional a la longitud', dx: 0, dy: -150, w: 330 },
      { at: [-1.8, -0.3, 0], t: 'varilla negativa: la carga/masa es <b>igual para todas</b>', dx: -40, dy: 110, w: 230 },
      { at: [4.1, 1.75, -0.3], t: '<span class="num">3</span><b>grande</b>: se enreda en la malla, avanza poco', dx: -10, dy: -105, w: 190, c: '#c01818' },
      { at: [6.0, -1.4, -0.3], t: '<b>pequeña</b>: pasa por los huecos, llega lejos', dx: 20, dy: 90, w: 180, c: '#c01818' },
      { at: [7.95, 0, -0.6], t: 'campo eléctrico: hacia el <b>+</b>', dx: 95, dy: 0, w: 120 },
      { at: [2.65, -2.0, -0.6], t: '<b>gel</b> de poliacrilamida = malla', dx: -130, dy: 60, w: 160 },
    ] };
} },

// ---------- MALDI ----------
x_maldi: { w: 1150, h: 680, build: function (T, S, H) {
  H.box([0, -0.25, 0], [9, 0.5, 4], '#b8bcc4', { metalness: 0.6, roughness: 0.35 });
  const r = H.rnd;
  for (let i = 0; i < 26; i++) { const x = -3.6 + r() * 7.2, z = -1.5 + r() * 3; const h = 0.25 + r() * 0.35;
    const m = H.box([x, h / 2, z], [0.45, h, 0.45], '#f6e7a8', { rot: [0, r() * 3, 0], roughness: 0.25, transparent: true, opacity: 0.9 });
    if (i % 3 === 0) H.sphere([x, h * 0.55, z + 0.12], 0.1, '#7a3fc0'); }
  // láser
  H.cyl([-6.5, 5.0, 1.0], [0.0, 0.3, 0.0], 0.09, '#8a2be2', { emissive: '#8a2be2', emissiveIntensity: 0.8, transparent: true, opacity: 0.8 });
  H.sphere([0, 0.35, 0], 0.35, '#ffd0ff', { emissive: '#ff66ff', emissiveIntensity: 0.6, transparent: true, opacity: 0.55 });
  // pluma
  for (let i = 0; i < 40; i++) { const h = 0.6 + r() * 3.0, sp = 0.15 + h * 0.28; H.sphere([(r() - .5) * 2 * sp, h, (r() - .5) * 2 * sp], 0.07, '#e8d27a'); }
  for (const [x, y] of [[-0.35, 2.3], [0.45, 3.2], [0.0, 4.3]]) { H.blob([x, y, 0.2], 0.2, '#7a3fc0', { seed: x * 7 }); H.txt('+', [x + 0.28, y + 0.25, 0.4], 0.3, '#d01010'); }
  H.box([0, 5.3, 0], [4, 0.08, 2.5], '#666', { metalness: 0.5 }); H.cyl([0, 5.2, 0], [0, 5.4, 0], 0.4, '#222');
  H.arrow([1.6, 3.0, 0], [1.6, 4.8, 0], 0.04, '#555');
  return { cam: [3.5, 4.8, 11.5], target: [0, 2.0, 0], fov: 42, title: 'MALDI: el láser vaporiza la matriz y se lleva la proteína con un protón',
    labels: [
      { at: [2.6, 0.3, 1.2], t: '<span class="num">1</span>placa con <b>cristales de matriz</b> (amarillo) que llevan dentro la proteína (morado)', dx: 120, dy: 70, w: 230 },
      { at: [-3.2, 2.6, 0.5], t: '<span class="num">2</span><b>láser UV pulsado</b>: lo absorbe la <b>matriz</b>, no la proteína', dx: -110, dy: -40, w: 210, c: '#6a1bb2' },
      { at: [0, 0.4, 0], t: '<span class="num">3</span>la matriz se <b>vaporiza</b> de golpe (desorción)', dx: -260, dy: 110, w: 190 },
      { at: [0.45, 3.2, 0.2], t: '<span class="num">4</span>la proteína sale al gas y la matriz le cede <b>un H⁺</b>: [M+H]⁺, casi siempre <b>una sola carga</b>', dx: 230, dy: -30, w: 250 },
      { at: [1.8, 5.3, 0], t: '<span class="num">5</span>rejilla con voltaje: acelera los iones hacia el TOF', dx: 190, dy: 50, w: 210 },
    ] };
} },

// ---------- TOF ----------
x_tof: { w: 1200, h: 560, build: function (T, S, H) {
  H.cyl([-6.2, 0, 0], [6.4, 0, 0], 1.0, '#cfe8ff', { material: H.glass('#dde6ee', 0.14), open: true });
  H.box([-6.6, 0, 0], [0.12, 2.3, 2.3], '#d01010', { transparent: true, opacity: 0.85 }); H.box([-5.8, 0, 0], [0.05, 2.3, 2.3], '#777', { transparent: true, opacity: 0.5 });
  H.txt('+', [-6.6, 1.5, 0], 0.5, '#d01010');
  H.box([6.6, 0, 0], [0.2, 2.2, 2.2], '#2c2c2c', { metalness: 0.4 });
  H.sphere([4.6, 0.25, 0], 0.16, '#18a07a'); H.txt('+', [4.6, 0.6, 0.1], 0.28, '#d01010');
  H.sphere([1.6, -0.2, 0.1], 0.3, '#1f6fd1'); H.txt('+', [1.6, 0.42, 0.2], 0.3, '#d01010');
  H.sphere([-1.6, 0.1, 0], 0.48, '#e8202a'); H.txt('+', [-1.6, 0.85, 0.2], 0.32, '#d01010');
  H.arrow([4.9, 0.25, 0], [5.9, 0.25, 0], 0.035, '#18a07a'); H.arrow([2.0, -0.2, 0.1], [2.7, -0.2, 0.1], 0.035, '#1f6fd1'); H.arrow([-1.0, 0.1, 0], [-0.6, 0.1, 0], 0.035, '#e8202a');
  return { cam: [0, 3.3, 11.5], target: [0, 0, 0], fov: 40, title: 'Tiempo de vuelo (TOF): todos reciben el mismo empujón; los ligeros llegan antes',
    labels: [
      { at: [-6.2, -1.0, 0], t: '<span class="num">1</span>placas con voltaje: <b>misma energía</b> para todos los iones de igual carga (½ m v² = z e V)', dx: 20, dy: 110, w: 270 },
      { at: [0.5, 1.0, 0], t: '<span class="num">2</span>tubo de vuelo <b>sin campo</b> y en vacío', dx: 0, dy: -100, w: 210 },
      { at: [4.6, 0.25, 0], t: '<b>ligero</b> → más rápido → llega primero', dx: 60, dy: 120, w: 170, c: '#0f7a5b' },
      { at: [1.6, -0.5, 0.1], t: 'medio', dx: 0, dy: 105, w: 80, c: '#1f6fd1' },
      { at: [-1.6, -0.4, 0], t: '<b>pesado</b> → lento → llega el último', dx: -70, dy: 125, w: 170, c: '#c01818' },
      { at: [6.6, 1.1, 0], t: '<span class="num">3</span><b>detector</b>: mide el tiempo de llegada; t ∝ √(m/z)', dx: -20, dy: -110, w: 200 },
    ] };
} },

// ---------- DLS ----------
x_dls: { w: 1150, h: 660, build: function (T, S, H) {
  H.box([0, 0, 0], [2.0, 3.0, 2.0], '#cfe8ff', { material: H.glass('#cfe8ff', 0.22) });
  const r = H.rnd;
  for (let i = 0; i < 14; i++) { const p = [(r() - .5) * 1.6, (r() - .5) * 2.4, (r() - .5) * 1.6]; H.sphere(p, 0.09, '#18a07a');
    const q = [p[0] + (r() - .5) * .5, p[1] + (r() - .5) * .5, p[2] + (r() - .5) * .5]; H.tube([p, [(p[0] + q[0]) / 2 + .1, (p[1] + q[1]) / 2 - .1, (p[2] + q[2]) / 2], q], 0.012, '#18a07a'); }
  for (let i = 0; i < 3; i++) { const p = [(r() - .5) * 1.2, (r() - .5) * 2.0, (r() - .5) * 1.2]; H.sphere(p, 0.24, '#e8202a');
    H.tube([p, [p[0] + .08, p[1] + .05, p[2]], [p[0] + .12, p[1] - .02, p[2] + .05]], 0.015, '#e8202a'); }
  H.cyl([-7, 0, 0], [0, 0, 0], 0.07, '#ff2a2a', { emissive: '#ff0000', emissiveIntensity: 0.7 }); H.box([-7.4, 0, 0], [0.8, 0.6, 0.6], '#333');
  // dispersión
  for (const d of [[2.5, 2.2, 0], [3.2, 0.6, 0.8], [2.6, -1.8, -0.6], [-0.5, 3.0, 0.4], [3.4, 0.2, -0.4]]) H.cyl([0, 0, 0], d, 0.025, '#ff7a7a', { transparent: true, opacity: 0.7 });
  H.box([3.7, 0.3, 0], [0.4, 0.8, 0.8], '#2c2c2c', { metalness: 0.4 });
  return { cam: [1.5, 2.2, 11], target: [0.2, 0.2, 0], fov: 40, title: 'DLS: la luz que rebota en partículas que se mueven parpadea',
    light: [3, 8, 9],
    labels: [
      { at: [-6.6, 0.3, 0], t: '<span class="num">1</span><b>láser</b>', dx: 40, dy: -70, w: 90 },
      { at: [0.9, 1.4, 0.9], t: '<span class="num">2</span>cubeta: las partículas se mueven al azar (<b>movimiento browniano</b>)', dx: -270, dy: -80, w: 230 },
      { at: [-0.3, -0.8, 0.5], t: '<b>pequeñas</b>: se mueven <b>rápido</b> → la señal parpadea deprisa', dx: -250, dy: 110, w: 210, c: '#0f7a5b' },
      { at: [0.3, 0.6, -0.2], t: '<b>grandes</b>: lentas → parpadeo lento, pero dispersan <b>muchísima más luz</b> (∝ r⁶)', dx: 60, dy: 175, w: 240, c: '#c01818' },
      { at: [3.7, 0.7, 0], t: '<span class="num">3</span><b>detector</b>: registra cómo fluctúa la intensidad → autocorrelación → D → radio hidrodinámico (Stokes-Einstein)', dx: 40, dy: -150, w: 280 },
    ],
    svg: '<g transform="translate(880,470)"><rect x="-10" y="-10" width="250" height="140" fill="white" stroke="#444" rx="6"/><text x="0" y="8" font-size="13" font-family="DejaVu Sans">intensidad en el detector</text>' +
      '<polyline fill="none" stroke="#18a07a" stroke-width="1.6" points="' + Array.from({length: 90}, (_, i) => (i * 2.5) + ',' + (45 + 14 * Math.sin(i * 1.3) * Math.cos(i * 0.47)).toFixed(1)).join(' ') + '"/>' +
      '<polyline fill="none" stroke="#e8202a" stroke-width="1.6" points="' + Array.from({length: 90}, (_, i) => (i * 2.5) + ',' + (100 + 14 * Math.sin(i * 0.18) * Math.cos(i * 0.07)).toFixed(1)).join(' ') + '"/>' +
      '<text x="0" y="128" font-size="12" font-family="DejaVu Sans" fill="#555">tiempo (µs) →</text></g>' };
} },

// ---------- AUC ----------
x_auc: { w: 1150, h: 680, build: function (T, S, H) {
  H.cyl([0, -0.3, 0], [0, 0.3, 0], 4.2, '#a9aeb6', { metalness: 0.5, roughness: 0.35, seg: 80, transparent: true, opacity: 0.55, depthWrite: false });
  H.cyl([0, 0.3, 0], [0, 1.2, 0], 0.35, '#666', { metalness: 0.6 });
  // celda en forma de sector (cuña) con ventana
  const sh = new T.Shape(); const a0 = -0.22, a1 = 0.22, r0 = 1.4, r1 = 3.7;
  sh.moveTo(r0 * Math.cos(a0), r0 * Math.sin(a0)); sh.absarc(0, 0, r1, a0, a1, false); sh.lineTo(r0 * Math.cos(a1), r0 * Math.sin(a1)); sh.absarc(0, 0, r0, a1, a0, true);
  const g = new T.ExtrudeGeometry(sh, { depth: 0.7, bevelEnabled: false }); const m = new T.Mesh(g, H.glass('#cfe8ff', 0.35)); m.rotation.x = -Math.PI / 2; m.position.y = -0.34; S.add(m);
  // gradiente de proteína (más cerca del fondo)
  const r = H.rnd;
  for (let i = 0; i < 90; i++) { const rr = r0 + 0.15 + (r1 - r0 - 0.25) * Math.pow(r(), 0.35), a = a0 * 0.85 + (a1 - a0) * 0.85 * r();
    H.sphere([rr * Math.cos(a), 0.05 + r() * 0.45, -rr * Math.sin(a)], 0.06, '#7a3fc0'); }
  H.arrow([1.6, 1.1, 0], [3.5, 1.1, 0], 0.05, '#d01010'); H.arrow([3.2, 1.6, 0], [2.0, 1.6, 0], 0.05, '#1f6fd1');
  H.cyl([2.6, 4.5, 0], [2.6, -3.5, 0], 0.06, '#ffd84a', { emissive: '#ffcc00', emissiveIntensity: 0.6, transparent: true, opacity: 0.8 });
  H.box([2.6, -3.7, 0], [0.8, 0.3, 0.8], '#2c2c2c');
  H.tube([[-2.5, 0.9, 2.8], [-3.4, 0.9, 0.5], [-2.9, 0.9, -2.0]], 0.04, '#444'); H.cone([-2.9, 0.9, -2.0], [-2.2, 0.9, -2.8], 0.12, '#444');
  return { cam: [1.0, 4.2, 10.5], target: [1.3, -0.3, 0], fov: 44, title: 'Ultracentrifugación analítica: centrifugar y fotografiar la celda mientras gira',
    labels: [
      { at: [-3.1, 0.9, 0.8], t: 'el rotor gira a <b>miles de rpm</b>', dx: -90, dy: -40, w: 150 },
      { at: [3.6, 0.35, 0], t: '<b>celda en forma de sector</b> con ventanas: el fondo está lejos del eje', dx: 170, dy: 30, w: 210 },
      { at: [3.0, 1.1, 0], t: '<b>sedimentación</b>: la fuerza centrífuga empuja hacia el fondo', dx: 190, dy: -60, w: 210, c: '#c01818' },
      { at: [2.3, 1.6, 0], t: '<b>difusión</b>: tiende a igualar la concentración', dx: -230, dy: -50, w: 190, c: '#1f6fd1' },
      { at: [2.6, -3.55, 0], t: 'detector óptico (absorbancia a 280 nm o interferencia): da c frente al radio', dx: 210, dy: 0, w: 220 },
      { at: [2.6, 2.4, 0], t: 'haz de luz que atraviesa la celda', dx: 170, dy: 0, w: 160 },
    ] };
} },

};
