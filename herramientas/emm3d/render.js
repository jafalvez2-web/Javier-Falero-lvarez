// usage: node render.js jobs.json outdir
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const jobs = JSON.parse(fs.readFileSync(process.argv[2]));
const out = process.argv[3];
const lib = fs.readFileSync(path.join(__dirname,'node_modules/3dmol/build/3Dmol-min.js'),'utf8');
(async () => {
  const b = await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
  const p = await b.newPage({viewport:{width:800,height:640}, deviceScaleFactor:2});
  await p.setContent(`<html><body style="margin:0;background:white"><div id="v" style="width:800px;height:640px;position:relative"></div><script>${lib}</script></body></html>`);
  for (const j of jobs) {
    const pdb = fs.readFileSync(j.pdb,'utf8');
    await p.evaluate(([pdb,j]) => {
      document.getElementById('v').innerHTML='';
      const v = $3Dmol.createViewer('v',{backgroundColor:'white', antialias:true});
      v.addModel(pdb,'pdb');
      const sel = j.sel || {};
      v.setStyle({},{});
      const ssc = a => a.ss==='h' ? '#e8202a' : a.ss==='s' ? '#18b4c8' : '#9a9a9a';
      const chainCols = ['#e8202a','#18b4c8','#f2a900','#7a3fc0','#2bb04a','#ff7fbf'];
      if (j.mode==='bbsticks') {
        v.setStyle(sel,{});
        if (j.cartoonAlpha) v.setStyle(sel,{cartoon:{colorfunc: ssc, opacity:j.cartoonAlpha, thickness:0.3}});
        const bb = Object.assign({}, sel, {atom:['N','CA','C','O']});
        v.addStyle(bb,{stick:{radius:0.22, colorscheme:'grayCarbon'}});
        if (j.cb) v.addStyle(Object.assign({}, sel, {atom:'CB'}),{stick:{radius:0.22, colorscheme:'grayCarbon'}});
      } else if (j.mode==='sticks' || j.mode==='sticksh') {
        v.setStyle(sel,{stick:{radius:0.25, colorscheme:'grayCarbon'}});
        if (j.ntlabel) { const at = v.selectedAtoms({atom:'N'}); if (at.length) v.addLabel('N-terminal',{position:at[0], screenOffset:{x:0,y:-55}, inFront:true, fontSize:22, fontColor:'black', backgroundColor:'#ffe08a', backgroundOpacity:0.9}); }
      } else if (j.mode==='rainbow') {
        v.setStyle(sel,{cartoon:{color:'spectrum', thickness:0.4}});
      } else if (j.mode==='chain') {
        const chs = [...new Set(v.selectedAtoms({}).map(a=>a.chain))];
        chs.forEach((c,i)=>v.setStyle({chain:c},{cartoon:{color:chainCols[i%6], thickness:0.4}}));
      } else if (j.mode==='domains') {
        v.setStyle({},{cartoon:{color:'#cccccc', thickness:0.4}});
        for (const [a,b,c,ch] of j.domains) v.setStyle(ch?{chain:ch,resi:a+'-'+b}:{resi:a+'-'+b},{cartoon:{color:c, thickness:0.4}});
      } else {
        v.setStyle(sel,{cartoon:{colorfunc: ssc, thickness:0.4}});
      }
      if (j.sticks) v.addStyle(j.sticks,{stick:{radius:0.22, colorscheme:'orangeCarbon'}});
      if (j.hetero) v.addStyle({hetflag:true, not:{resn:['HOH','SO4','GOL','EDO','PO4','CL','NA','CA','MN','ZN','CU','FE']}},{stick:{radius:0.25}});
      if (j.ions) v.addStyle({resn:j.ions},{sphere:{scale:0.9}});
      if (j.spheres) v.addStyle(j.spheres,{sphere:{scale:0.8}});
      if (j.extra) for (const e of j.extra) v.addStyle(e.sel, e.style);
      if (j.setx) for (const e of j.setx) v.setStyle(e.sel, e.style);
      if (j.hbonds) {
        const at = v.selectedAtoms(sel);
        const O = at.filter(a=>a.atom==='O'), N = at.filter(a=>a.atom==='N' && a.resn!=='PRO');
        for (const o of O) for (const n of N) {
          const d = Math.hypot(o.x-n.x,o.y-n.y,o.z-n.z);
          const ok = j.hblist ? j.hblist.some(([x,y])=>x===o.resi && y===n.resi) : (o.chain!==n.chain || Math.abs(o.resi-n.resi)>=(j.hbmin||2));
          if (d>2.5 && d<3.6 && ok)
            v.addCylinder({start:{x:o.x,y:o.y,z:o.z}, end:{x:n.x,y:n.y,z:n.z}, radius:0.09, color:j.hbcolor||'#f2a900', dashed:true, dashLength:0.25, gapLength:0.2, fromCap:1, toCap:1});
        }
      }
      if (j.lines) for (const L of j.lines) { const A = v.selectedAtoms(L.a)[0], B = v.selectedAtoms(L.b)[0]; if (A && B) { v.addCylinder({start:{x:A.x,y:A.y,z:A.z}, end:{x:B.x,y:B.y,z:B.z}, radius:0.25, color:L.color||'black', dashed:true, dashLength:0.8, gapLength:0.5, fromCap:1, toCap:1}); if (L.text) v.addLabel(L.text,{position:{x:(A.x+B.x)/2,y:(A.y+B.y)/2,z:(A.z+B.z)/2}, inFront:true, fontSize:L.size||20, fontColor:'black', backgroundColor:'white', backgroundOpacity:0.9}); } }
      window.__co = [];
      if (j.labels && j.callout) for (const L of j.labels) { const at = v.selectedAtoms(L.sel); if (at.length) { const c = at.reduce((s,a)=>({x:s.x+a.x/at.length,y:s.y+a.y/at.length,z:s.z+a.z/at.length}),{x:0,y:0,z:0}); window.__co.push({L, c}); } }
      if (j.labels && !j.callout) for (const L of j.labels) { const at = v.selectedAtoms(L.sel); if (at.length) v.addLabel(L.text,{position:at[0], inFront:true, fontSize:L.size||20, fontColor:L.color||'black', backgroundColor:L.bg||'white', backgroundOpacity:L.bgo===undefined?0.85:L.bgo, borderThickness:0, screenOffset:L.off||{x:0,y:0}}); }
      v.zoomTo(sel);
      if (j.rot) for (const [ax,deg] of j.rot) v.rotate(deg,ax);
      if (j.zoom) v.zoom(j.zoom);
      v.render();
      window.__co = window.__co.map(o => Object.assign({}, o.L, {pos: v.modelToScreen(o.c)}));
    }, [pdb,j]);
    if (j.callout) { const co = await p.evaluate(() => window.__co); fs.writeFileSync(path.join(out, j.name + '.json'), JSON.stringify(co)); }
    await p.waitForTimeout(700);
    await p.screenshot({path: path.join(out, j.name + '.png')});
    console.log('ok', j.name);
  }
  await b.close();
})();
