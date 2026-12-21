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
      if (j.mode==='sticks') {
        v.setStyle(sel,{stick:{radius:0.25, colorscheme:'grayCarbon'}});
        if (j.ntlabel) { const at = v.selectedAtoms({atom:'N'}); if (at.length) v.addLabel('N-terminal',{position:at[0], screenOffset:{x:0,y:-55}, inFront:true, fontSize:22, fontColor:'black', backgroundColor:'#ffe08a', backgroundOpacity:0.9}); }
      } else if (j.mode==='rainbow') {
        v.setStyle(sel,{cartoon:{color:'spectrum', thickness:0.4}});
      } else if (j.mode==='chain') {
        const chs = [...new Set(v.selectedAtoms({}).map(a=>a.chain))];
        chs.forEach((c,i)=>v.setStyle({chain:c},{cartoon:{color:chainCols[i%6], thickness:0.4}}));
      } else if (j.mode==='domains') {
        v.setStyle({},{cartoon:{color:'#cccccc', thickness:0.4}});
        for (const [a,b,c] of j.domains) v.setStyle({resi:a+'-'+b},{cartoon:{color:c, thickness:0.4}});
      } else {
        v.setStyle(sel,{cartoon:{colorfunc: ssc, thickness:0.4}});
      }
      if (j.sticks) v.addStyle(j.sticks,{stick:{radius:0.22, colorscheme:'orangeCarbon'}});
      if (j.hetero) v.addStyle({hetflag:true, not:{resn:['HOH','SO4','GOL','EDO','PO4','CL','NA','CA','MN','ZN','CU','FE']}},{stick:{radius:0.25}});
      if (j.ions) v.addStyle({resn:j.ions},{sphere:{scale:0.9}});
      if (j.spheres) v.addStyle(j.spheres,{sphere:{scale:0.8}});
      v.zoomTo(sel);
      if (j.rot) for (const [ax,deg] of j.rot) v.rotate(deg,ax);
      if (j.zoom) v.zoom(j.zoom);
      v.render();
    }, [pdb,j]);
    await p.waitForTimeout(700);
    await p.screenshot({path: path.join(out, j.name + '.png')});
    console.log('ok', j.name);
  }
  await b.close();
})();
