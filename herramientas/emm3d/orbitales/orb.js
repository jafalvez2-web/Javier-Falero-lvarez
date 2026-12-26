const fs=require('fs'),path=require('path');const {chromium}=require('playwright');
const lib=fs.readFileSync('node_modules/3dmol/build/3Dmol-min.js','utf8');
const D='/tmp/claude-0/s/592342318563/scratchpad/orb/';
const xyz=fs.readFileSync(D+'nma_o.xyz','utf8');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:800},deviceScaleFactor:2});
await p.setContent(`<html><body style="margin:0"><div id="v" style="width:900px;height:800px;position:relative"></div><script>${lib}</script></body></html>`);
for(const k of process.argv.slice(2)){
 const cube=k==='none'?null:fs.readFileSync(D+'o'+k+'.cube','utf8');
 await p.evaluate(([xyz,cube])=>{document.getElementById('v').innerHTML='';
  const v=$3Dmol.createViewer('v',{backgroundColor:'white',antialias:true});
  v.addModel(xyz,'xyz');
  v.setStyle({},{stick:{radius:0.17,colorscheme:'Jmol'},sphere:{scale:0.27,colorscheme:'Jmol'}});
  v.setStyle({elem:'H'},{stick:{radius:0.12,colorscheme:'Jmol'},sphere:{scale:0.2,colorscheme:'Jmol'}});
  if(cube){ v.addVolumetricData(cube,'cube',{isoval:0.06,color:'#2f6fd6',opacity:0.78,smoothness:3});
   v.addVolumetricData(cube,'cube',{isoval:-0.06,color:'#e04b3a',opacity:0.78,smoothness:3});}
  v.zoomTo(); v.zoom(1.5); v.render(); window._v=v;},[xyz,cube]);
 await p.waitForTimeout(800);
 await p.screenshot({path:D+'r_'+k+'.png'});}
await b.close();})();
