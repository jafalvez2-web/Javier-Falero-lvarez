// Escenas 3D de procesos del Tema 3 (espectroscopía). Render: node scene3d.js esc_T03.js outdir
module.exports = {

// ---------- Absorción: Lambert-Beer ----------
x_lambert: { w: 1150, h: 560, build: function (T, S, H) {
  H.box([0, 0, 0], [3.0, 2.4, 2.0], '#cfe8ff', { material: H.glass('#cfe8ff', 0.2) });
  const r = H.rnd;
  for (let i = 0; i < 26; i++) H.blob([(r() - .5) * 2.6, (r() - .5) * 2.0, (r() - .5) * 1.6], 0.13, '#7a3fc0', { seed: i });
  // haz que se debilita: segmentos de radio y opacidad decrecientes
  H.cyl([-6, 0, 0], [-1.5, 0, 0], 0.32, '#8ad0ff', { emissive: '#5ab0ff', emissiveIntensity: 0.5, transparent: true, opacity: 0.85 });
  for (let k = 0; k < 6; k++) { const x0 = -1.5 + k * 0.5; H.cyl([x0, 0, 0], [x0 + 0.5, 0, 0], 0.32 - k * 0.04, '#8ad0ff', { emissive: '#5ab0ff', emissiveIntensity: 0.5, transparent: true, opacity: 0.8 - k * 0.1 }); }
  H.cyl([1.5, 0, 0], [5.5, 0, 0], 0.1, '#8ad0ff', { emissive: '#5ab0ff', emissiveIntensity: 0.5, transparent: true, opacity: 0.45 });
  H.box([-6.4, 0, 0], [0.8, 1.0, 1.0], '#333'); H.box([5.9, 0, 0], [0.6, 1.0, 1.0], '#2c2c2c');
  H.arrow([-1.5, -1.6, 1.0], [1.5, -1.6, 1.0], 0.03, '#333'); H.arrow([1.5, -1.6, 1.0], [-1.5, -1.6, 1.0], 0.03, '#333');
  return { cam: [0, 2.4, 10.5], target: [0, -0.2, 0], fov: 42, title: 'Absorción (Lambert-Beer): la luz se va gastando al cruzar la muestra',
    labels: [
      { at: [-6.4, 0.5, 0], t: 'lámpara + monocromador: luz de una λ, intensidad <b>I₀</b>', dx: 30, dy: -90, w: 200 },
      { at: [0.3, 1.1, 0.8], t: 'cubeta: cada molécula (morado) <b>absorbe</b> parte de los fotones', dx: 60, dy: -110, w: 230 },
      { at: [0, -1.6, 1.0], t: '<b>l</b> = paso óptico (1 cm)', dx: 0, dy: 50, w: 160 },
      { at: [4.0, 0.1, 0], t: 'sale menos luz: <b>I</b> &lt; I₀', dx: 0, dy: -80, w: 150 },
      { at: [5.9, -0.5, 0], t: 'detector → <b>A = log(I₀/I) = ε · c · l</b>: más moléculas o más camino → más absorbancia', dx: -40, dy: 110, w: 270 },
    ] };
} },

// ---------- Fluorescencia del Trp: enterrado frente a expuesto ----------
x_fluo: { w: 1200, h: 640, build: function (T, S, H) {
  const trp = (c) => { // indol: anillo de 6 + anillo de 5
    const pts6 = [], pts5 = []; for (let i = 0; i < 6; i++) { const a = i / 6 * 6.283; pts6.push([c[0] + 0.32 * Math.cos(a), c[1] + 0.32 * Math.sin(a), c[2]]); }
    for (let i = 0; i < 6; i++) { H.cyl(pts6[i], pts6[(i + 1) % 6], 0.05, '#666'); H.sphere(pts6[i], 0.08, i === 0 ? '#666' : '#666'); }
    const p1 = pts6[0], p2 = pts6[1], q1 = [p1[0] + 0.32, p1[1] + 0.05, c[2]], q2 = [p2[0] + 0.3, p2[1] + 0.2, c[2]], n = [q1[0] + 0.05, q1[1] + 0.2, c[2]];
    H.cyl(p1, q1, 0.05, '#666'); H.cyl(q1, n, 0.05, '#666'); H.cyl(n, q2, 0.05, '#666'); H.cyl(q2, p2, 0.05, '#666'); H.sphere(n, 0.1, '#1f3fd1'); H.sphere(q1, 0.08, '#666'); H.sphere(q2, 0.08, '#666');
  };
  // izquierda: Trp enterrado en la proteína (blob translúcido)
  H.blob([-3.2, 0, 0], 2.0, '#f2a541', { material: new T.MeshStandardMaterial({ color: '#f2a541', transparent: true, opacity: 0.32, depthWrite: false }), bump: 0.1, seed: 2 });
  trp([-3.3, 0, 0]);
  H.photon([-7.0, 2.6, 0], [-3.5, 0.35, 0], '#7a3fc0', { waves: 7, amp: 0.15 });
  H.photon([-3.0, -0.3, 0], [-0.6, -2.8, 0], '#1f6fd1', { waves: 5, amp: 0.17 });
  // derecha: Trp expuesto al agua
  H.blob([3.6, -0.3, -0.8], 1.6, '#f2a541', { material: new T.MeshStandardMaterial({ color: '#f2a541', transparent: true, opacity: 0.32, depthWrite: false }), bump: 0.25, seed: 7 });
  trp([3.3, 1.2, 0.6]);
  const r = H.rnd;
  for (let i = 0; i < 14; i++) { const a = r() * 6.283, b = r() * 3.14, R = 1.0 + r() * 0.3; const o = [3.45 + R * Math.cos(a) * Math.sin(b), 1.25 + R * Math.cos(b) * 0.8, 0.6 + R * Math.sin(a) * Math.sin(b) * 0.6];
    H.sphere(o, 0.11, '#e8202a'); H.sphere([o[0] + 0.12, o[1] + 0.09, o[2]], 0.065, '#f4f4f4'); H.sphere([o[0] - 0.12, o[1] + 0.09, o[2]], 0.065, '#f4f4f4'); }
  H.photon([0.2, 3.6, 0.5], [3.1, 1.5, 0.6], '#7a3fc0', { waves: 7, amp: 0.15 });
  H.photon([3.7, 1.0, 0.6], [6.6, -1.8, 0.6], '#18a07a', { waves: 3.5, amp: 0.2, r: 0.035 });
  return { cam: [0, 0.6, 12.5], target: [0, 0.2, 0], fov: 42, title: 'Fluorescencia del Trp: el color que emite dice dónde está',
    labels: [
      { at: [-5.3, 1.6, 0], t: 'excitación a <b>280–295 nm</b> (UV)', dx: -20, dy: -80, w: 170, c: '#6a1bb2' },
      { at: [-3.4, 0.4, 0], t: 'Trp <b>enterrado</b> en el núcleo hidrofóbico (proteína plegada)', dx: -150, dy: 160, w: 220 },
      { at: [-1.4, -1.7, 0], t: 'emite a <b>≈ 330 nm</b> (azul): entorno <b>apolar</b>', dx: 130, dy: 60, w: 200, c: '#1f6fd1' },
      { at: [3.0, 1.1, 0.6], t: 'Trp <b>expuesto</b> (proteína desplegada) rodeado de <b>agua</b> (rojo y blanco)', dx: -40, dy: -170, w: 220 },
      { at: [5.6, -0.8, 0.6], t: 'emite a <b>≈ 350 nm</b>: el agua le quita energía → <b>desplazamiento al rojo</b> (y suele bajar la intensidad)', dx: 20, dy: 130, w: 260, c: '#0f7a5b' },
    ] };
} },

// ---------- FRET ----------
x_fret: { w: 1200, h: 620, build: function (T, S, H) {
  const dom = (p, c, s) => H.blob(p, 1.0, c, { bump: 0.15, seed: s, material: new T.MeshStandardMaterial({ color: c, transparent: true, opacity: 0.55, depthWrite: false }) });
  // estado cerrado (izquierda)
  dom([-4.6, 0, 0], '#9fb7e8', 1); dom([-2.9, 0.1, 0], '#f3c9a0', 2); H.tube([[-4.6, -0.9, 0], [-3.8, -1.5, 0.3], [-2.9, -0.9, 0]], 0.06, '#999');
  H.sphere([-4.0, 0.3, 0.6], 0.22, '#1fb5c9', { emissive: '#1fb5c9', emissiveIntensity: 0.4 }); H.sphere([-3.3, 0.35, 0.6], 0.22, '#f2c200', { emissive: '#f2c200', emissiveIntensity: 0.4 });
  H.arrow([-3.85, 0.65, 0.6], [-3.45, 0.68, 0.6], 0.025, '#d01010', { head: 0.12 });
  H.photon([-7.4, 2.4, 0.6], [-4.15, 0.45, 0.6], '#3b4fd8', { waves: 6 });
  H.photon([-3.2, 0.2, 0.6], [-1.0, -2.2, 0.6], '#f2c200', { waves: 4, amp: 0.2 });
  // estado abierto (derecha)
  dom([1.8, 0, 0], '#9fb7e8', 1); dom([5.6, 0.4, 0], '#f3c9a0', 2); H.tube([[1.8, -0.9, 0], [3.7, -1.3, 0.3], [5.6, -0.5, 0]], 0.06, '#999');
  H.sphere([2.4, 0.3, 0.6], 0.22, '#1fb5c9', { emissive: '#1fb5c9', emissiveIntensity: 0.4 }); H.sphere([5.0, 0.6, 0.6], 0.22, '#f2c200', { emissive: '#f2c200', emissiveIntensity: 0.4 });
  H.photon([-0.8, 2.6, 0.6], [2.25, 0.45, 0.6], '#3b4fd8', { waves: 6 });
  H.photon([2.5, 0.1, 0.6], [4.0, -2.4, 0.6], '#1fb5c9', { waves: 4, amp: 0.2 });
  H.arrow([2.7, 1.2, 0.6], [4.75, 1.4, 0.6], 0.02, '#333'); H.arrow([4.75, 1.4, 0.6], [2.7, 1.2, 0.6], 0.02, '#333');
  return { cam: [0, 0.8, 12.5], target: [0, 0, 0], fov: 42, title: 'FRET: una «regla» molecular de 1–10 nm',
    labels: [
      { at: [-4.0, 0.1, 0.6], t: '<b>donador</b> (cian)', dx: -110, dy: 70, w: 110, c: '#0f8fa0' },
      { at: [-3.3, 0.6, 0.6], t: '<b>aceptor</b> (amarillo)', dx: 60, dy: -120, w: 120, c: '#a88400' },
      { at: [-3.65, 0.68, 0.6], t: '<b>cerca</b> (r ≲ R₀): el donador pasa su energía al aceptor <b>sin emitir</b> un fotón', dx: -150, dy: -150, w: 230, c: '#c01818' },
      { at: [-1.6, -1.6, 0.6], t: 'emite el <b>aceptor</b> → E alta', dx: 40, dy: 70, w: 160, c: '#a88400' },
      { at: [3.7, 1.3, 0.6], t: '<b>lejos</b> (r ≫ R₀): no hay transferencia', dx: 70, dy: -110, w: 180 },
      { at: [3.5, -1.6, 0.6], t: 'emite el <b>donador</b> → E baja', dx: 90, dy: 70, w: 160, c: '#0f8fa0' },
      { x: 600, y: 590, t: 'E = 1 / [1 + (r/R₀)⁶] &nbsp;·&nbsp; a r = R₀, E = 50 % &nbsp;·&nbsp; depende de la distancia a la <b>sexta potencia</b>', w: 640 },
    ] };
} },

// ---------- CD: luz circularmente polarizada ----------
x_cd: { w: 1200, h: 720, build: function (T, S, H) {
  const spiral = (y0, z0, hand, c, amp, x0, x1, fade) => { // punta del vector E que gira
    const pts = []; for (let i = 0; i <= 300; i++) { const x = x0 + (x1 - x0) * i / 300, ph = hand * x * 2.4, a = amp(x);
      pts.push([x, y0 + a * Math.cos(ph), z0 + a * Math.sin(ph)]); }
    H.tube(pts, 0.04, c);
    for (let x = x0; x <= x1; x += 0.6) { const ph = hand * x * 2.4, a = amp(x); H.arrow([x, y0, z0], [x, y0 + a * Math.cos(ph), z0 + a * Math.sin(ph)], 0.018, c, { head: 0.12 }); }
    H.cyl([x0, y0, z0], [x1, y0, z0], 0.012, '#999');
  };
  // muestra con hélice α
  H.box([0, 0, 0], [1.4, 4.6, 2.2], '#cfe8ff', { material: H.glass('#cfe8ff', 0.18) });
  H.helix([0, -1.4, 0], [0, 1.4, 0], 0.28, '#e8202a', { turns: 4 });
  // izquierda (antes): misma amplitud; derecha (después): distinta amplitud
  const before = (x) => 0.75;
  spiral(1.5, 0, 1, '#1f6fd1', x => x < 0 ? 0.75 : 0.75, -6.5, -0.8);
  spiral(-1.5, 0, -1, '#e8202a', x => 0.75, -6.5, -0.8);
  spiral(1.5, 0, 1, '#1f6fd1', x => 0.75, 0.8, 6.0);
  spiral(-1.5, 0, -1, '#e8202a', x => 0.45, 0.8, 6.0);
  return { cam: [-6.5, 3.6, 10.5], target: [0, 0, 0], fov: 44, title: 'Dicroísmo circular: la hélice absorbe distinto la luz que gira a izquierdas y a derechas',
    labels: [
      { at: [-5.0, 2.3, 0], t: 'luz polarizada circularmente a <b>izquierdas</b> (L): la punta del campo eléctrico dibuja un sacacorchos', dx: -30, dy: -110, w: 270, c: '#1f6fd1' },
      { at: [-5.0, -2.3, 0], t: 'luz polarizada a <b>derechas</b> (R), misma intensidad al entrar', dx: 30, dy: 70, w: 230, c: '#c01818' },
      { at: [0, 1.2, 0.3], t: 'muestra <b>quiral</b> (aquí una hélice α, que es una espiral con mano)', dx: 40, dy: -175, w: 220 },
      { at: [4.4, 2.3, 0], t: 'L sale casi igual', dx: 60, dy: -70, w: 130, c: '#1f6fd1' },
      { at: [4.4, -1.95, 0], t: 'R se absorbe <b>más</b>: sale más débil', dx: 70, dy: 90, w: 170, c: '#c01818' },
      { x: 900, y: 672, t: 'CD = A<sub>L</sub> − A<sub>R</sub> (en elipticidad, θ). Barriendo λ sale el espectro: α → mínimos a 208 y 222 nm', w: 420 },
    ] };
} },

// ---------- IR: vibración del C=O y puente de H ----------
x_ir: { w: 1150, h: 620, build: function (T, S, H) {
  const at = (p, el) => H.sphere(p, { C: 0.32, O: 0.3, N: 0.3, H: 0.18 }[el], { C: '#555', O: '#e8202a', N: '#1f3fd1', H: '#f0f0f0' }[el]);
  const bond = (a, b, dbl) => { if (!dbl) H.cyl(a, b, 0.09, '#9a9a9a'); else { H.cyl([a[0] - 0.12, a[1], a[2]], [b[0] - 0.12, b[1], b[2]], 0.07, '#9a9a9a'); H.cyl([a[0] + 0.12, a[1], a[2]], [b[0] + 0.12, b[1], b[2]], 0.07, '#9a9a9a'); } };
  // enlace peptídico de arriba
  const Ca1 = [-3, 1.6, 0], C1 = [-1.6, 1.6, 0], O1 = [-1.6, 0.35, 0], N1 = [-0.3, 2.2, 0], H1 = [-0.3, 3.2, 0], Ca2 = [1.0, 1.6, 0];
  [[Ca1, 'C'], [C1, 'C'], [O1, 'O'], [N1, 'N'], [H1, 'H'], [Ca2, 'C']].forEach(([p, e]) => at(p, e));
  bond(Ca1, C1); bond(C1, O1, true); bond(C1, N1); bond(N1, H1); bond(N1, Ca2);
  // segunda cadena debajo (dona el N-H al C=O)
  const N2 = [-1.6, -1.6, 0], H2 = [-1.6, -0.65, 0], Ca3 = [-3.0, -2.1, 0], C3 = [-0.3, -2.1, 0];
  [[N2, 'N'], [H2, 'H'], [Ca3, 'C'], [C3, 'C']].forEach(([p, e]) => at(p, e)); bond(N2, H2); bond(N2, Ca3); bond(N2, C3);
  for (let y = -0.4; y < 0.1; y += 0.14) H.sphere([-1.6, y, 0], 0.035, '#1f6fd1');
  // flechas de estiramiento
  H.arrow([-1.15, 1.15, 0.4], [-1.15, 2.05, 0.4], 0.03, '#d01010'); H.arrow([-1.15, 0.8, 0.4], [-1.15, -0.1, 0.4], 0.03, '#d01010');
  // muelle conceptual a la derecha
  const sp = []; for (let i = 0; i <= 200; i++) { const t = i / 200; sp.push([4.2 + 0.25 * Math.cos(t * 12 * 6.283), 1.6 - t * 2.4, 0.25 * Math.sin(t * 12 * 6.283)]); }
  H.sphere([4.2, 1.9, 0], 0.4, '#555'); H.tube(sp, 0.04, '#888'); H.sphere([4.2, -1.1, 0], 0.38, '#e8202a'); H.arrow([4.9, 1.0, 0], [4.9, -0.6, 0], 0.03, '#d01010'); H.arrow([4.9, -0.6, 0], [4.9, 1.0, 0], 0.03, '#d01010');
  return { cam: [0.6, 0.4, 11.5], target: [0.4, 0.2, 0], fov: 42, title: 'IR: la banda amida I es el «muelle» C=O del enlace peptídico',
    labels: [
      { at: [-1.6, 1.6, 0], t: 'C del carbonilo', dx: -150, dy: -60, w: 120 },
      { at: [-1.6, 0.35, 0], t: '<b>O</b> del C=O', dx: -170, dy: 0, w: 100, c: '#c01818' },
      { at: [-1.15, 0.6, 0.4], t: 'el C=O se <b>estira y se encoge</b>: absorbe IR a <b>1600–1700 cm⁻¹</b> (amida I)', dx: 250, dy: -40, w: 230, c: '#c01818' },
      { at: [-1.6, -0.2, 0], t: '<b>puente de H</b> con un N–H de otra parte de la cadena', dx: 230, dy: 40, w: 210, c: '#1f6fd1' },
      { at: [-0.3, 2.7, 0], t: 'N–H', dx: -70, dy: -50, w: 60 },
      { at: [4.2, 0.4, 0], t: 'como un <b>muelle</b>: el puente de H lo «afloja» y baja su frecuencia. Cada estructura tiene sus puentes → su frecuencia: <b>hélice ≈ 1650–1658</b>, <b>lámina ≈ 1620–1640</b>, amiloide ≈ 1615–1630', dx: 120, dy: 230, w: 330 },
    ] };
} },

};
