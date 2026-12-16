// Simula APIs externas maliciosas y verifica que ningún dato externo llegue como HTML sin escapar.
const fs=require('fs');
const EVIL='<img src=x onerror="window.__xss=1">';
function run(file,payload,vals,submit){
  const js=fs.readFileSync('dist/js/'+file,'utf8');const els={};let handler;
  const get=id=>els[id]||(els[id]={value:vals[id]||'',innerHTML:'',textContent:'',options:[{value:'2026'},{value:'2027'}],dataset:{},classList:{add(){}},scrollIntoView(){},addEventListener(t,f){if(t==='submit')handler=f}});
  global.fetch=async()=>({json:async()=>payload});
  const doc={getElementById:get,createElement:()=>get('cal'),querySelector:()=>({insertAdjacentElement(){}})};
  new Function('document','alert','fetch',js)(doc,m=>{},global.fetch);
  return {els,go:async()=>{if(handler&&submit)await handler({preventDefault(){}})}};
}
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
  let bad=0;const chk=(name,html)=>{const ok=!/<img\s/i.test(html);console.log((ok?'OK   ':'FALLA')+' '+name);if(!ok)bad++;};
  let r=run('dolar-hoy.js',[{nombre:EVIL,compra:1,venta:1,casa:'blue',fechaActualizacion:'2026-01-01'}],{m:'1',tipo:'blue',dir:'u'},true);await sleep(50);chk('dolar-hoy (tabla en vivo)',r.els.live.innerHTML);await r.go();await sleep(50);chk('dolar-hoy (resultado)',r.els.res.innerHTML);
  r=run('plazo-fijo.js',[{entidad:EVIL,tnaClientes:0.3}],{},false);await sleep(50);chk('plazo-fijo (selector de bancos)',r.els.b.innerHTML);
  r=run('feriados.js',[{nombre:EVIL,tipo:EVIL,fecha:'2026-01-01'}],{y:'2026'},true);await r.go();await sleep(50);chk('feriados (resultado)',r.els.res.innerHTML);chk('feriados (calendario)',r.els.cal.innerHTML);console.log(r.els.cal.innerHTML.includes('class="month"')?'OK    calendario renderizado (12 meses: '+(r.els.cal.innerHTML.match(/class="month"/g)||[]).length+')':'FALLA calendario no se renderizó');
  process.exit(bad?1:0);
})();
