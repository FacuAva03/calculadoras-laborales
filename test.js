const fs=require('fs');
function run(file,vals){
  const src=fs.readFileSync('dist/'+file,'utf8');
  const js=src.match(/<script>([\s\S]*?)<\/script>\s*<\/body>/)[1];
  const els={};const get=id=>els[id]||(els[id]={value:vals[id]||'',innerHTML:'',classList:{add(){}},scrollIntoView(){}, addEventListener(t,f){this.h=f}});
  const document={getElementById:get};
  global.document=document;global.alert=m=>console.log('ALERT',m);
  new Function('document','alert',js)(document,global.alert);
  get('f').h();
  return els.res.innerHTML.replace(/<[^>]+>/g,' ').replace(/\s+/g,' ');
}
console.log(run('aguinaldo.html',{s:'1000000',sem:'2'}));
console.log(run('vacaciones.html',{a:'3',s:'1000000'}));
console.log(run('horas-extras.html',{s:'1000000',h5:'10',h1:'4',div:'200'}));
console.log(run('sueldo-neto.html',{s:'1000000',sind:'2'}));
console.log(run('indemnizacion-despido.html',{s:'1000000',fi:'2020-03-01',fe:'2026-12-10',pre:'no'}));
