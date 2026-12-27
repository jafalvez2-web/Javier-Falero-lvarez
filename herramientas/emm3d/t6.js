// usage: node t6.js jobs.json outdir  (t5.js + cartoon coloreado por factor B, esferas y modo línea)
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const jobs = JSON.parse(fs.readFileSync(process.argv[2])); const out = process.argv[3];
const lib = fs.readFileSync(path.join(__dirname,'node_modules/3dmol/build/3Dmol-min.js'),'utf8');
(async () => {
  const b = await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  for (const j of jobs) {
    const W=j.w||800,H=j.h||640;
    const p = await b.newPage({viewport:{width:W,height:H}, deviceScaleFactor:2});
    await p.setContent(`<html><body style="margin:0;background:white"><div id="v" style="width:${W}px;height:${H}px;position:relative"></div><script>${lib}</script></body></html>`);
    const models = (j.models||[]).map(m => Object.assign({}, m, {txt: fs.readFileSync(m.pdb,'utf8')}));
    const vols = (j.vols||[]).map(o => Object.assign({}, o, {txt: fs.readFileSync(o.file,'utf8')}));
    const labs = await p.evaluate(([j,models,vols]) => {
      const v = $3Dmol.createViewer('v',{backgroundColor:'white', antialias:true});
      const ssc = a => a.ss==='h' ? '#e8202a' : a.ss==='s' ? '#18b4c8' : '#9a9a9a';
      const cc = ['#e8202a','#18b4c8','#f2a900','#7a3fc0','#2bb04a','#ff7fbf'];
      models.forEach((m,k) => {
        const mod = v.addModel(m.txt,'pdb');
        if (m.T) { const at = mod.selectedAtoms({}); for (const a of at) { const x=a.x,y=a.y,z=a.z, T=m.T; a.x=T[0]*x+T[1]*y+T[2]*z+T[3]; a.y=T[4]*x+T[5]*y+T[6]*z+T[7]; a.z=T[8]*x+T[9]*y+T[10]*z+T[11]; } }
        const s = Object.assign({model:mod}, m.sel||{});
        v.setStyle({model:mod},{});
        if (m.mode==='chain') { const chs=[...new Set(mod.selectedAtoms(m.sel||{}).map(a=>a.chain))]; chs.forEach((c,i)=>v.setStyle(Object.assign({model:mod,chain:c},m.sel||{}),{cartoon:{color:(m.colors||cc)[i%6], thickness:0.4, opacity:m.op||1}})); }
        else if (m.mode==='color') v.setStyle(s,{cartoon:{color:m.color, thickness:0.4, opacity:m.op||1}});
        else if (m.mode==='bfac') { const at=mod.selectedAtoms(s); const bs=at.map(a=>a.b); const lo=m.blo||Math.min(...bs), hi=m.bhi||Math.max(...bs); const g=new $3Dmol.Gradient.RWB(hi,lo); v.setStyle(s,{cartoon:{colorfunc:a=>g.valueToHex(Math.max(lo,Math.min(hi,a.b))), thickness:0.4}}); if (m.putty) for (const a of at) if (a.atom==='CA') v.addSphere({center:{x:a.x,y:a.y,z:a.z}, radius:0.25+1.6*Math.max(0,(a.b-lo)/(hi-lo))**1.5, color:g.valueToHex(Math.max(lo,Math.min(hi,a.b))), opacity:0.9}); }
        else if (m.mode==='sphere') v.setStyle(s,{sphere:(m.color && !m.cs) ? {scale:m.scale||1, color:m.color} : {scale:m.scale||1, colorscheme:m.cs||'Jmol'}});
        else if (m.mode==='line') v.setStyle(s,{stick:{radius:0.12, colorscheme:m.cs||'grayCarbon', opacity:m.op||1}});
        else if (m.mode==='stick') v.setStyle(s,{stick:(m.color && !m.cs) ? {radius:m.r||0.2, color:m.color} : {radius:m.r||0.2, colorscheme:m.cs||'grayCarbon'}}); else if (m.mode==='none') {} else v.setStyle(s,{cartoon:{colorfunc:ssc, thickness:0.4, opacity:m.op||1}});
        if (m.het) v.addStyle({model:mod, resn:m.het},{stick:{radius:0.22, colorscheme:m.hetc||'greenCarbon'}});
        if (m.hetsph) v.addStyle({model:mod, resn:m.hetsph},{sphere:{scale:0.8, colorscheme:m.hetc||'greenCarbon'}});
        if (m.surf) v.addSurface($3Dmol.SurfaceType.VDW,{opacity:m.surf, color:m.surfc||'#c8c8c8'},s);
      });
      for (const o of vols) { const vd = new $3Dmol.VolumeData(o.txt,'cube'); v.addIsosurface(vd,{isoval:o.iso, color:o.color||'#3a7bd5', opacity:o.op===undefined?0.6:o.op, wireframe:!!o.wire, smoothness:o.smooth||1}); }
      for (const B of (j.boxes||[])) v.addBox({center:{x:B.c[0],y:B.c[1],z:B.c[2]}, dimensions:{w:B.d[0],h:B.d[1],d:B.d[2]}, color:B.col||'#9ad0f5', opacity:B.op===undefined?0.25:B.op});
      for (const A of (j.arrows||[])) v.addArrow({start:{x:A.a[0],y:A.a[1],z:A.a[2]}, end:{x:A.b[0],y:A.b[1],z:A.b[2]}, radius:A.r||1, color:A.c||'black'});
      for (const S of (j.spheres||[])) v.addSphere({center:{x:S[0],y:S[1],z:S[2]}, radius:S[3], color:S[4]||'#f2a900', opacity:S[5]===undefined?1:S[5]});
      for (const C of (j.cyl||[])) v.addCylinder({start:{x:C.a[0],y:C.a[1],z:C.a[2]}, end:{x:C.b[0],y:C.b[1],z:C.b[2]}, radius:C.r||0.5, color:C.c||'black', opacity:C.op===undefined?1:C.op, dashed:!!C.dash, dashLength:1.2, gapLength:0.8, fromCap:1, toCap:1});
      const EXT = !!j.ext;  // etiquetas fuera del dibujo: no se pintan aquí, se devuelven sus posiciones en pantalla
      for (const L of (EXT ? (j.labels||[]).filter(L=>L.inside) : (j.labels||[]))) v.addLabel(L.t,{position:{x:L.p[0],y:L.p[1],z:L.p[2]}, inFront:true, fontSize:L.s||22, fontColor:L.c||'black', backgroundColor:L.bg||'white', backgroundOpacity:L.bgo===undefined?0.85:L.bgo, borderThickness:0, screenOffset:L.off||{x:0,y:0}});
      if (j.zoomatoms) v.zoomTo({model:v.getModel(0)}); else v.zoomTo();
      if (j.rot) for (const [ax,deg] of j.rot) v.rotate(deg,ax);
      v.zoom(j.zoom||1); v.render();
      return EXT ? (j.labels||[]).filter(L=>!L.inside).map(L => { const P = L.a||L.p; const q = v.modelToScreen({x:P[0],y:P[1],z:P[2]}); return {t:L.t, c:L.c||'#222222', s:L.s||22, x:q.x, y:q.y, side:L.side||null}; }) : null;
    }, [j,models,vols]);
    await p.waitForTimeout(900);
    await p.screenshot({path: path.join(out, j.name + '.png')}); await p.close();
    if (labs) fs.writeFileSync(path.join(out, j.name + '.labels.json'), JSON.stringify({scale:2, labels:labs}));
    console.log('ok', j.name);
  }
  await b.close();
})();
