// Escenas 3D de ácidos nucleicos y proteínas que los unen (Temas 12–15).
// uso: node render_na.js jobs.json outdir [ruta a 3Dmol-min.js]
// Cada trabajo: {name, pdb, w, h, styles:[[sel, style], ...], rot:[[eje, grados]], zoom, cyl:[{a:[x,y,z], b:[x,y,z], color}]}
const { chromium } = require('playwright'); const fs = require('fs'); const path = require('path');
const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3];
const lib = fs.readFileSync(process.argv[4] || path.join(__dirname, 'node_modules/3dmol/build/3Dmol-min.js'), 'utf8');
(async () => {
  const b = await chromium.launch({args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader']});
  for (const j of jobs) {
    const W = j.w || 800, H = j.h || 640;
    const p = await b.newPage({viewport: {width: W, height: H}, deviceScaleFactor: 2});
    await p.setContent(`<html><body style="margin:0;background:white"><div id="v" style="width:${W}px;height:${H}px;position:relative"></div><script>${lib}</script></body></html>`);
    const pdb = fs.readFileSync(j.pdb, 'utf8');
    await p.evaluate(([pdb, j]) => {
      const v = $3Dmol.createViewer('v', {backgroundColor: 'white', antialias: true});
      v.addModel(pdb, 'pdb'); v.setStyle({}, {});
      for (const [sel, st] of j.styles) v.addStyle(sel, st);
      if (j.cyl) for (const c of j.cyl) v.addCylinder({start: {x: c.a[0], y: c.a[1], z: c.a[2]}, end: {x: c.b[0], y: c.b[1], z: c.b[2]}, radius: c.r || 0.12, color: c.color || '#f2a900', dashed: true, dashLength: 0.25, gapLength: 0.2, fromCap: 1, toCap: 1});
      v.zoomTo(j.zoomsel || {});
      if (j.rot) for (const [ax, deg] of j.rot) v.rotate(deg, ax);
      if (j.zoom) v.zoom(j.zoom);
      v.render();
    }, [pdb, j]);
    await p.waitForTimeout(600);
    await p.screenshot({path: path.join(out, j.name + '.png')}); await p.close();
    console.log('ok', j.name);
  }
  await b.close();
})();
