def add(CALCS, calc):
    # ---------- DÓLAR ----------
    CALCS.append(calc("dolar-hoy","Dólar hoy en Argentina: cotización blue, oficial, MEP y conversor","Dólar hoy y conversor de dólares a pesos",
     "Cotización del dólar oficial, blue, MEP, CCL, tarjeta y mayorista actualizada. Convertí dólares a pesos y pesos a dólares.",
     """<div id="live" class="note">Cargando cotizaciones…</div>
<div class="row"><div><label>Monto</label><input id="m" inputmode="decimal" placeholder="100"></div>
<div><label>Convertir</label><select id="dir"><option value="u">Dólares a pesos</option><option value="p">Pesos a dólares</option></select></div></div>
<label>Tipo de dólar</label><select id="tipo"><option value="blue">Blue</option><option value="oficial">Oficial</option><option value="bolsa">MEP (bolsa)</option><option value="contadoconliqui">Contado con liquidación</option><option value="tarjeta">Tarjeta / turista</option><option value="mayorista">Mayorista</option></select>""",
     """const r=await (await fetch('https://dolarapi.com/v1/dolares')).json();const q=r.find(x=>x.casa===$('tipo').value);const m=num('m');
const venta=q.venta,compra=q.compra;const out=$('dir').value==='u'?m*compra:m/venta;
show([['Cotización '+q.nombre+' (compra / venta)',fmt(compra)+' / '+fmt(venta)],['Actualizado',new Date(q.fechaActualizacion).toLocaleString('es-AR')]],$('dir').value==='u'?out:out.toLocaleString('es-AR',{maximumFractionDigits:2})+' USD',$('dir').value==='u'?'Recibirías (al precio de compra)':'Podrías comprar (al precio de venta)');""",
     """<h2>Qué es cada cotización del dólar</h2><ul><li><strong>Oficial:</strong> el que cotizan los bancos.</li><li><strong>Blue:</strong> el del mercado informal.</li><li><strong>MEP / bolsa:</strong> se compra legalmente con bonos y se vende en dólares.</li><li><strong>Contado con liquidación (CCL):</strong> similar al MEP pero para girar dólares al exterior.</li><li><strong>Tarjeta o turista:</strong> el oficial más impuestos, para consumos en moneda extranjera.</li><li><strong>Mayorista:</strong> el que se opera entre bancos y empresas.</li></ul>
<p>Los valores se consultan en tiempo real a DolarApi cada vez que abrís la página. Son referenciales: la operación real depende de dónde compres o vendas.</p>""",
     [("¿Cuál es el dólar blue hoy?","Mirá la tabla de arriba: se actualiza cada vez que abrís la página."),("¿Qué diferencia hay entre dólar MEP y blue?","El MEP es una operación legal con bonos; el blue es informal. Suelen cotizar parecido."),("¿Cuándo se actualiza?","Los valores se traen en vivo cada vez que cargás la página.")],
     "Todas las cotizaciones y conversor.",
     init="""fetch('https://dolarapi.com/v1/dolares').then(r=>r.json()).then(d=>{$('live').innerHTML='<table>'+d.map(x=>'<tr><td>'+esc(x.nombre)+'</td><td>Compra '+esc(fmt(x.compra))+' · Venta '+esc(fmt(x.venta))+'</td></tr>').join('')+'</table>';}).catch(()=>{$('live').textContent='No pudimos cargar las cotizaciones ahora.';});""",
     cat="Dinero y dólar"))
    # ---------- INFLACIÓN ----------
    CALCS.append(calc("inflacion-actualizar-monto","Calculadora de inflación Argentina: actualizá un monto por IPC","Calculadora de inflación: actualizar un monto por IPC",
     "Mirá cuánto vale hoy un monto de hace meses o años usando la inflación mensual oficial (IPC del INDEC).",
     """<label>Monto original ($)</label><input id="m" inputmode="decimal" placeholder="100000">
<div class="row"><div><label>Mes de origen</label><input id="d" type="month" min="2017-01"></div><div><label>Actualizar hasta</label><input id="h" type="month"></div></div>""",
     """const r=await (await fetch('https://api.argentinadatos.com/v1/finanzas/indices/inflacion')).json();const d=$('d').value,h=$('h').value,m=num('m');
if(!d||!h||h<=d||!m){alert('Completá el monto y dos meses (el segundo posterior al primero).');return;}
let f=1,n=0;r.forEach(x=>{const k=x.fecha.slice(0,7);if(k>d&&k<=h){f*=1+x.valor/100;n++;}});
show([['Meses considerados',n+' meses'],['Inflación acumulada',((f-1)*100).toFixed(1)+'%']],m*f,'Ese monto equivale a');""",
     """<h2>Cómo se actualiza por inflación</h2><p>Se multiplica el monto por la variación de precios de cada mes posterior al mes de origen, hasta el mes elegido (inclusive). Usamos el IPC mensual publicado por el INDEC.</p><p>El último mes disponible es el último dato que publicó el INDEC; si elegís un mes más reciente, no se computa.</p>""",
     [("¿Qué índice se usa?","El IPC nivel general nacional del INDEC."),("¿Sirve para actualizar un alquiler?","Si tu contrato se ajusta por IPC, sí. Para ICL o CAC usá el índice del contrato.")],
     "Cuánto vale hoy un monto de antes.",cat="Dinero y dólar"))
    # ---------- ALQUILER ----------
    CALCS.append(calc("alquiler-aumento","Calculadora de aumento de alquiler por IPC (inflación) Argentina","Calculadora de aumento de alquiler por inflación",
     "Calculá cuánto sube tu alquiler según la inflación (IPC) acumulada desde el último ajuste.",
     """<label>Alquiler actual ($)</label><input id="m" inputmode="decimal" placeholder="500000">
<label>Mes del último ajuste (o de inicio del contrato)</label><input id="d" type="month" min="2017-01">
<label>Meses a ajustar</label><select id="n"><option value="3">3 (trimestral)</option><option value="4">4 (cuatrimestral)</option><option value="6">6 (semestral)</option><option value="12">12 (anual)</option></select>""",
     """const r=await (await fetch('https://api.argentinadatos.com/v1/finanzas/indices/inflacion')).json();const d=$('d').value,m=num('m'),n=+$('n').value;
if(!d||!m){alert('Completá el alquiler y el mes del último ajuste.');return;}
const meses=r.map(x=>x);let f=1,c=0,ult='';for(const x of meses){const k=x.fecha.slice(0,7);if(k>d&&c<n){f*=1+x.valor/100;c++;ult=k;}}
if(c<n){alert('Todavía no hay '+n+' meses de inflación publicados desde esa fecha. Se publicaron '+c+'.');}
show([['Meses de inflación aplicados',c+' meses'],['Aumento',((f-1)*100).toFixed(1)+'%'],['Hasta el mes',ult||'-']],m*f,'Nuevo alquiler');""",
     """<h2>Cómo se ajusta un alquiler por IPC</h2><p>Se toma la inflación mensual de los meses transcurridos desde el último ajuste y se acumula (se multiplican los factores, no se suman). Si el contrato dice ajuste cada 3 meses, se toman 3 meses de IPC.</p>
<p class="note">Desde el DNU 70/2023 las partes pueden pactar libremente el índice y la frecuencia. Si tu contrato usa ICL, CAC o un porcentaje fijo, esta calculadora no aplica. Revisá la cláusula de actualización.</p>""",
     [("¿Cada cuánto se puede aumentar el alquiler?","Lo que digan las partes en el contrato. Es común trimestral, cuatrimestral o semestral."),("¿Se suman o se multiplican los porcentajes?","Se multiplican: la inflación es acumulativa.")],
     "Cuánto sube tu alquiler por IPC.",cat="Vivienda"))
    # ---------- PLAZO FIJO ----------
    CALCS.append(calc("plazo-fijo","Calculadora de plazo fijo con tasas de bancos de hoy","Calculadora de plazo fijo (con tasas actuales)",
     "Calculá cuánto ganás con un plazo fijo en pesos usando la TNA actual de cada banco.",
     """<label>Banco (tasa para clientes)</label><select id="b"><option value="">Cargando bancos…</option></select>
<div class="row"><div><label>Monto ($)</label><input id="m" inputmode="decimal" placeholder="1000000"></div><div><label>Plazo (días)</label><input id="p" inputmode="numeric" value="30"></div></div>""",
     """const tna=parseFloat($('b').value);const m=num('m'),p=num('p')||30;if(!tna||!m){alert('Elegí un banco y un monto.');return;}
const i=m*tna*p/365;const tea=(Math.pow(1+tna*p/365,365/p)-1)*100;
show([['TNA',(tna*100).toFixed(2)+'%'],['Capital',m],['Interés ganado en '+p+' días',i],['TEA equivalente',tea.toFixed(2)+'%']],m+i,'Cobrás al vencimiento');""",
     """<h2>Cómo se calcula el interés</h2><p>Interés = capital × TNA × días ÷ 365. La TNA (tasa nominal anual) cambia seguido y la informan los bancos al BCRA. Las tasas del selector se traen al abrir la página.</p><p class="note">Es una estimación sin impuestos ni inflación: un plazo fijo puede perderle a los precios aunque dé interés.</p>""",
     [("¿Qué es la TNA?","La tasa nominal anual: el interés que pagaría el banco en un año sin reinvertir."),("¿Cuál banco paga más?","Cambia todos los días: comparalos en el selector.")],
     "Interés con la tasa de cada banco.",
     init="""fetch('https://api.argentinadatos.com/v1/finanzas/tasas/plazoFijo').then(r=>r.json()).then(d=>{const l=d.filter(x=>x.tnaClientes>0).sort((a,b)=>b.tnaClientes-a.tnaClientes);$('b').innerHTML=l.map(x=>'<option value="'+esc(Number(x.tnaClientes))+'">'+esc(x.entidad)+' — '+esc((Number(x.tnaClientes)*100).toFixed(2))+'% TNA</option>').join('');}).catch(()=>{$('b').innerHTML='<option value="">No pudimos cargar las tasas</option>';});""",
     cat="Dinero y dólar"))
    # ---------- FERIADOS ----------
    CALCS.append(calc("feriados","Feriados Argentina 2026 y 2027: calendario completo","Feriados en Argentina",
     "Calendario anual de feriados nacionales, mes por mes, con el tipo de cada uno, para planificar vacaciones y fines de semana largos.",
     """<label>Año</label><select id="y"><option>2026</option><option>2027</option></select>""",
     """const r=await (await fetch('https://api.argentinadatos.com/v1/feriados/'+$('y').value)).json();
const dias=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
renderCal(+$('y').value,r);
show(r.map(x=>{const d=new Date(x.fecha+'T12:00:00');return [x.nombre+' ('+x.tipo+')',d.toLocaleDateString('es-AR')+' · '+dias[d.getDay()]];}),r.length+' feriados','Feriados del año');""",
     """<h2>Tipos de feriado</h2><ul><li><strong>Inamovibles:</strong> se celebran el día exacto.</li><li><strong>Trasladables:</strong> se mueven al lunes o al día que fije el Gobierno.</li><li><strong>Puente:</strong> días no laborables con fines turísticos (los define el Poder Ejecutivo).</li></ul><p>Un feriado trabajado se paga el doble. Un día no laborable es optativo para el empleador.</p>""",
     [("¿Cuántos feriados hay por año?","Depende del año: suman los inamovibles, los trasladables y los puentes."),("¿Cuánto se paga un feriado trabajado?","El doble de un día normal (100% de recargo).")],
     "Calendario anual y lista con día de la semana.",init=r"""const MESES=['Enero','Febrero','Marzo','Abril','Mayo','Junio','Julio','Agosto','Septiembre','Octubre','Noviembre','Diciembre'];
const DIAS=['domingo','lunes','martes','miércoles','jueves','viernes','sábado'];
let calEl=null,calMap={};
function renderCal(year,data){
 calMap={};data.forEach(x=>{(calMap[x.fecha]=calMap[x.fecha]||[]).push(x)});
 if(!calEl){calEl=document.createElement('section');calEl.id='cal';document.querySelector('.tool').insertAdjacentElement('afterend',calEl);
  calEl.addEventListener('click',e=>{const b=e.target.closest('button[data-k]');if(!b)return;const hs=calMap[b.dataset.k]||[];const d=new Date(b.dataset.k+'T12:00:00');
   $('calinfo').textContent=DIAS[d.getDay()]+' '+d.toLocaleDateString('es-AR')+' · '+hs.map(x=>x.nombre+' ('+x.tipo+')').join(' + ');});}
 const hoy=new Date();const hk=hoy.getFullYear()+'-'+String(hoy.getMonth()+1).padStart(2,'0')+'-'+String(hoy.getDate()).padStart(2,'0');
 let h='<h2>Calendario '+esc(year)+'</h2><div class="callegend"><span><i class="k ina"></i>Inamovible</span><span><i class="k tra"></i>Trasladable</span><span><i class="k pue"></i>Puente / no laborable</span><span><i class="k hoy"></i>Hoy</span></div><div class="calinfo" id="calinfo">Tocá un día marcado para ver qué feriado es.</div><div class="calgrid">';
 for(let m=0;m<12;m++){
  const dim=new Date(year,m+1,0).getDate();const off=(new Date(year,m,1).getDay()+6)%7;
  h+='<div class="month"><h3>'+MESES[m]+'</h3><div class="wd"><b>L</b><b>M</b><b>M</b><b>J</b><b>V</b><b>S</b><b>D</b></div><div class="days">';
  for(let i=0;i<off;i++)h+='<span class="d e"></span>';
  for(let d=1;d<=dim;d++){
   const key=year+'-'+String(m+1).padStart(2,'0')+'-'+String(d).padStart(2,'0');const hs=calMap[key];const dow=(off+d-1)%7;
   let cls='d'+(dow>=5?' we':'')+(key===hk?' hoy':'');
   if(hs){const t=hs[0].tipo;cls+=' h '+(t==='puente'?'pue':t==='trasladable'?'tra':'ina');h+='<button type="button" class="'+cls+'" data-k="'+esc(key)+'" aria-label="'+esc(d+' de '+MESES[m]+': '+hs.map(x=>x.nombre).join(', '))+'">'+d+'</button>';}
   else h+='<span class="'+cls+'">'+d+'</span>';
  }
  h+='</div></div>';
 }
 calEl.innerHTML=h+'</div>';
}
const ysel=$('y');const cy=String(new Date().getFullYear());if([...ysel.options].some(o=>o.value===cy))ysel.value=cy;
async function loadCal(){try{const r=await (await fetch('https://api.argentinadatos.com/v1/feriados/'+ysel.value)).json();renderCal(+ysel.value,r);}catch(e){}}
ysel.addEventListener('change',loadCal);loadCal();""",cat="Laboral"))
    # ---------- IVA ----------
    CALCS.append(calc("calculadora-iva","Calculadora de IVA Argentina: sumar y quitar el 21%","Calculadora de IVA (21%, 10,5% y 27%)",
     "Sumá o quitá el IVA a un precio: calculá el neto, el IVA y el total con las alícuotas de Argentina.",
     """<label>Monto ($)</label><input id="m" inputmode="decimal" placeholder="10000">
<div class="row"><div><label>Alícuota</label><select id="a"><option value="21">21% (general)</option><option value="10.5">10,5%</option><option value="27">27%</option></select></div>
<div><label>Operación</label><select id="o"><option value="s">Sumar IVA (el monto es neto)</option><option value="q">Quitar IVA (el monto incluye IVA)</option></select></div></div>""",
     """const m=num('m'),a=parseFloat($('a').value)/100;const neto=$('o').value==='s'?m:m/(1+a);const iva=neto*a;
show([['Neto (sin IVA)',neto],['IVA ('+(a*100)+'%)',iva]],neto+iva,'Precio final con IVA');""",
     """<h2>Cómo se calcula el IVA</h2><p>Para sumarlo: precio neto × (1 + alícuota). Para quitarlo de un precio final: precio ÷ (1 + alícuota). Por ejemplo, $12.100 con IVA del 21% son $10.000 netos y $2.100 de IVA.</p>""",
     [("¿Cuál es la alícuota general del IVA?","21%. Hay 10,5% para algunos bienes y 27% para ciertos servicios."),("¿Cómo saco el IVA de un precio final?","Dividilo por 1,21 (si la alícuota es 21%).")],
     "Sumar o quitar IVA.",cat="Impuestos"))
