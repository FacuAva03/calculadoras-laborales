# Genera el sitio estático en dist/. Uso: python build.py
import os, json, shutil, html, hashlib
BASE = (os.environ.get("BASE_URL") or "https://facuava03.github.io/calculadoras-laborales").rstrip("/")
SITE = "Calculadoras AR"
from theme import CSS, ico, LOGO, EMPTY
JS_COMMON = """
const $=id=>document.getElementById(id);
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const fmt=n=>new Intl.NumberFormat('es-AR',{style:'currency',currency:'ARS',maximumFractionDigits:2}).format(n);
function show(rows,total,label){let h='<div class="note">'+esc(label)+'</div><div class="big">'+esc(typeof total==='string'?total:fmt(total))+'</div>';
 if(rows.length){h+='<table>'+rows.map(r=>'<tr><td>'+esc(r[0])+'</td><td>'+esc(typeof r[1]==='number'?fmt(r[1]):r[1])+'</td></tr>').join('')+'</table>';}
 const e=$('res');e.innerHTML=h;e.classList.add('on');e.scrollIntoView({behavior:'smooth',block:'nearest'});}
const num=id=>parseFloat($(id).value.replace(',','.'))||0;
"""
CSP="default-src 'none'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; connect-src https://dolarapi.com https://api.argentinadatos.com; base-uri 'none'; form-action 'none'"
ADS = '<div class="ad"><!-- ANUNCIO: pegar acá el bloque de AdSense cuando lo aprueben --></div>'

def calc(slug, title, h1, desc, form, js, explain, faqs, short, init='', cat='Laboral'):
    return dict(slug=slug,title=title,h1=h1,desc=desc,form=form,js=js,explain=explain,faqs=faqs,short=short,init=init,cat=cat)

CALCS = []

CALCS.append(calc("aguinaldo","Calculadora de aguinaldo (SAC) 2026 Argentina","Calculadora de aguinaldo (SAC)",
 "Calculá tu aguinaldo o medio aguinaldo en Argentina: completo o proporcional según los días trabajados en el semestre.",
 """<label>Mejor sueldo bruto del semestre ($)</label><input id="s" inputmode="decimal" placeholder="1500000">
<div class="row"><div><label>Semestre</label><select id="sem"><option value="1">1º (enero-junio)</option><option value="2">2º (julio-diciembre)</option></select></div>
<div><label>Días trabajados en el semestre</label><input id="d" inputmode="numeric" placeholder="Dejalo vacío si trabajaste todo el semestre"></div></div>""",
 """const s=num('s');const sem=$('sem').value;const tot=sem==='1'?181:184;let d=num('d');if(!d||d>tot)d=tot;
const sac=s/2*d/tot;show([['Mejor remuneración del semestre',s],['Aguinaldo completo (50%)',s/2],['Días trabajados',d+' de '+tot]],sac,'Tu aguinaldo estimado (bruto)');""",
 """<h2>Cómo se calcula el aguinaldo</h2><p>El Sueldo Anual Complementario (SAC) es el <strong>50% de la mejor remuneración mensual, normal y habitual</strong> que cobraste en el semestre (Ley 23.041). Se paga en dos cuotas: hasta el 30 de junio y hasta el 18 de diciembre.</p>
<p>Si no trabajaste todo el semestre, se paga en proporción a los días trabajados: <em>mejor sueldo ÷ 2 × días trabajados ÷ días del semestre</em>. Al monto se le descuentan los aportes de ley (17%), igual que al sueldo.</p>""",
 [("¿El aguinaldo es sobre el sueldo bruto o neto?","Se calcula sobre el bruto. Después se descuentan jubilación, obra social y PAMI, entonces cobrás menos que el 50% del sueldo neto."),
  ("¿Cuándo se paga?","La primera cuota vence el 30 de junio y la segunda el 18 de diciembre (con tolerancia de 4 días hábiles)."),
  ("¿Qué pasa si renuncio o me despiden?","Te corresponde el aguinaldo proporcional a los días trabajados del semestre en curso.")],
 "Sueldo anual complementario, completo o proporcional."))

CALCS.append(calc("vacaciones","Calculadora de vacaciones Argentina: días y pago","Calculadora de vacaciones",
 "Cuántos días de vacaciones te corresponden según la antigüedad y cuánto te tienen que pagar (Ley de Contrato de Trabajo, art. 150 y 155).",
 """<label>Años de antigüedad</label><input id="a" inputmode="numeric" placeholder="3">
<label>Sueldo bruto mensual ($)</label><input id="s" inputmode="decimal" placeholder="1500000">""",
 """const a=num('a'),s=num('s');let d=a<=5?14:a<=10?21:a<=20?28:35;
const vd=s/25;show([['Días de vacaciones corridos',d+' días'],['Valor de cada día (sueldo ÷ 25)',vd],['Plus vacacional (lo que cobrás de más por irte)',vd*d-s*d/30]],vd*d,'Pago total de las vacaciones');""",
 """<h2>Días de vacaciones según antigüedad</h2><ul><li>Hasta 5 años: <strong>14 días</strong> corridos</li><li>Más de 5 y hasta 10: <strong>21 días</strong></li><li>Más de 10 y hasta 20: <strong>28 días</strong></li><li>Más de 20 años: <strong>35 días</strong></li></ul>
<p>Para el pago, la ley divide el sueldo mensual por 25 (art. 155) y lo multiplica por los días que te corresponden. Es más que sueldo ÷ 30, por eso en vacaciones "cobrás más".</p>
<p>Si todavía no cumpliste 6 meses trabajados en el año, te corresponde 1 día de descanso cada 20 días efectivamente trabajados.</p>""",
 [("¿Los días de vacaciones son corridos o hábiles?","Son corridos: cuentan sábados, domingos y feriados."),
  ("¿Cuándo tengo que tomarlas?","Entre el 1 de octubre y el 30 de abril, y el empleador debe avisarte con 45 días de anticipación."),
  ("¿Se pueden cobrar sin tomarlas?","No, salvo que termine la relación laboral: ahí se pagan las no gozadas.")],
 "Días que te tocan y cuánto cobrás."))

CALCS.append(calc("indemnizacion-despido","Calculadora de indemnización por despido sin causa Argentina","Calculadora de indemnización por despido sin causa",
 "Estimá la indemnización por despido sin causa en Argentina: antigüedad, preaviso, integración del mes, SAC y vacaciones proporcionales.",
 """<label>Mejor remuneración mensual, normal y habitual ($)</label><input id="s" inputmode="decimal" placeholder="1500000">
<div class="row"><div><label>Fecha de ingreso</label><input id="fi" type="date"></div><div><label>Fecha de despido</label><input id="fe" type="date"></div></div>
<label>¿Te dieron el preaviso?</label><select id="pre"><option value="no">No, me despidieron sin preaviso</option><option value="si">Sí, trabajé el preaviso</option></select>""",
 """const s=num('s');const pd=v=>{const x=v.split('-');return new Date(+x[0],+x[1]-1,+x[2]);};const fi=pd($('fi').value),fe=pd($('fe').value);
if(!s||isNaN(fi)||isNaN(fe)||fe<=fi){alert('Completá sueldo y fechas válidas.');return;}
let m=(fe.getFullYear()-fi.getFullYear())*12+fe.getMonth()-fi.getMonth();if(fe.getDate()<fi.getDate())m--;
let años=Math.floor(m/12),rest=m%12;if(rest>3)años++;if(años<1)años=1;
const indem=s*años;
let pre=0,preTxt='Preaviso otorgado';
if($('pre').value==='no'){pre=m<3?s/2:(m<=60?s:s*2);preTxt='Preaviso omitido';}
const fin=new Date(fe.getFullYear(),fe.getMonth()+1,0).getDate();
const integ=$('pre').value==='no'?s/30*(fin-fe.getDate()):0;
const sacPre=(pre+integ)/12;
const ini=fe.getMonth()<6?new Date(fe.getFullYear(),0,1):new Date(fe.getFullYear(),6,1);
const dSem=Math.round((fe-ini)/864e5)+1,totSem=fe.getMonth()<6?181:184;
const sacProp=s/2*dSem/totSem;
const ant=m/12;const dv=ant<=5?14:ant<=10?21:ant<=20?28:35;
const iniA=new Date(fe.getFullYear(),0,1);const dA=Math.round((fe-iniA)/864e5)+1;
const vacProp=dv*dA/365*s/25;
const total=indem+pre+integ+sacPre+sacProp+vacProp;
show([['Indemnización por antigüedad ('+años+' '+(años===1?'año':'años')+')',indem],[preTxt,pre],['Integración mes de despido',integ],['SAC sobre preaviso e integración',sacPre],['SAC proporcional',sacProp],['Vacaciones proporcionales',vacProp]],total,'Estimación total (bruto, antes de descuentos)');""",
 """<h2>Qué incluye la indemnización por despido sin causa</h2><ul>
<li><strong>Antigüedad (art. 245 LCT):</strong> un mes de sueldo por cada año trabajado o fracción mayor a 3 meses, con un mínimo de un mes.</li>
<li><strong>Preaviso (art. 231):</strong> 15 días en período de prueba, 1 mes hasta 5 años de antigüedad y 2 meses si superás los 5 años. Si no te lo dieron, se paga.</li>
<li><strong>Integración del mes de despido (art. 233):</strong> los días que faltan hasta fin de mes si no te dieron preaviso.</li>
<li><strong>SAC y vacaciones proporcionales:</strong> lo devengado y no cobrado.</li></ul>
<p class="note"><strong>Importante:</strong> es una estimación. La base de cálculo tiene un tope (3 veces el promedio salarial del convenio, con piso de 2/3 del sueldo) que depende de tu convenio colectivo y que esta calculadora no aplica. Los montos reales también pueden variar por antigüedad, adicionales y fallos. Consultá con un abogado laboralista o tu sindicato antes de firmar nada.</p>""",
 [("¿Con 3 meses de antigüedad cobro indemnización?","Si estás en período de prueba (primeros 3 meses) no corresponde indemnización por antigüedad, solo lo proporcional."),
  ("¿Qué pasa si me despiden con causa?","No hay indemnización por antigüedad ni preaviso: solo lo ya devengado (días trabajados, SAC y vacaciones proporcionales)."),
  ("¿Tributa ganancias o aportes?","La indemnización por antigüedad y preaviso no lleva aportes. Consultá con un contador para tu caso.")],
 "Antigüedad, preaviso, integración, SAC y vacaciones."))

CALCS.append(calc("horas-extras","Calculadora de horas extras Argentina (50% y 100%)","Calculadora de horas extras",
 "Calculá cuánto te tienen que pagar por horas extras al 50% y al 100% en Argentina, según tu sueldo bruto mensual.",
 """<label>Sueldo bruto mensual ($)</label><input id="s" inputmode="decimal" placeholder="1500000">
<div class="row"><div><label>Horas extras al 50% (días hábiles)</label><input id="h5" inputmode="decimal" placeholder="10"></div>
<div><label>Horas extras al 100% (sábados tarde, domingos, feriados)</label><input id="h1" inputmode="decimal" placeholder="4"></div></div>
<label>Horas mensuales de tu jornada</label><select id="div"><option value="200">Jornada completa de 48 hs semanales (divisor 200)</option><option value="173">Jornada de 40 hs semanales (divisor aprox. 173)</option></select>""",
 """const s=num('s'),h5=num('h5'),h1=num('h1'),dv=parseFloat($('div').value);const v=s/dv;
show([['Valor de la hora normal',v],['Hora al 50%',v*1.5],['Hora al 100%',v*2],['Horas al 50% ×'+h5,v*1.5*h5],['Horas al 100% ×'+h1,v*2*h1]],v*1.5*h5+v*2*h1,'Total a cobrar por horas extras (bruto)');""",
 """<h2>Cómo se pagan las horas extras</h2><p>Primero se calcula el valor de la hora normal. Para sueldos mensuales con jornada de 48 horas semanales se usa el divisor 200 (sueldo ÷ 200).</p>
<ul><li><strong>Recargo del 50%:</strong> días hábiles y sábados hasta las 13 hs.</li><li><strong>Recargo del 100%:</strong> sábados desde las 13 hs, domingos y feriados.</li></ul>
<p>El límite legal es de 3 horas diarias, 48 semanales y 200 anuales. Algunos convenios usan otro divisor: revisá el tuyo.</p>""",
 [("¿Las horas extras pagan aportes?","Sí, forman parte de la remuneración y tienen los mismos descuentos de ley."),
  ("¿Puedo negarme a hacer horas extras?","Salvo razones de peligro o fuerza mayor, el empleador no puede obligarte; son voluntarias dentro de los topes legales."),
  ("¿Hay topes de horas extras?","Sí: 3 diarias, 48 semanales y 200 anuales.")],
 "Al 50% y al 100% según tu sueldo."))

CALCS.append(calc("sueldo-neto","Calculadora de sueldo neto Argentina: de bruto a bolsillo","Calculadora de sueldo neto (de bruto a bolsillo)",
 "Pasá tu sueldo bruto a neto: descuentos de jubilación, obra social, PAMI y sindicato en Argentina.",
 """<label>Sueldo bruto mensual ($)</label><input id="s" inputmode="decimal" placeholder="1500000">
<label>Aporte sindical / cuota sindical (%) — opcional</label><input id="sind" inputmode="decimal" placeholder="2">""",
 """const s=num('s'),sd=num('sind');
const j=s*.11,os=s*.03,p=s*.03,sn=s*sd/100;const neto=s-j-os-p-sn;
show([['Sueldo bruto',s],['Jubilación (11%)',-j],['Obra social (3%)',-os],['PAMI / Ley 19.032 (3%)',-p],['Sindicato ('+sd+'%)',-sn]],neto,'Sueldo neto estimado (lo que te depositan)');""",
 """<h2>Descuentos habituales del recibo de sueldo</h2><ul><li>Jubilación: <strong>11%</strong></li><li>Obra social: <strong>3%</strong></li><li>INSSJP (PAMI): <strong>3%</strong></li><li>Sindicato: entre 1% y 3% según el gremio</li></ul>
<p>En total, el descuento base es del <strong>17%</strong>. Si tu sueldo supera cierto monto también puede aplicar el impuesto a las Ganancias, que esta calculadora no estima. Sobre el aguinaldo y las horas extras se descuenta lo mismo.</p>""",
 [("¿Cuánto me descuentan del sueldo en Argentina?","El descuento base es del 17% (11% jubilación, 3% obra social y 3% PAMI), más la cuota sindical si estás afiliado."),
  ("¿El bruto es lo que dice mi contrato?","Normalmente sí: el bruto es el total antes de descuentos y el neto es lo que cobrás en mano."),
  ("¿Y si quiero saber cuánto bruto necesito para cobrar cierto neto?","Dividí el neto por 0,83 (si no pagás sindicato).")],
 "De bruto a lo que te depositan."))

def page(title,desc,path,body,extra_ld="",script="",hero=False):
    return f"""<!DOCTYPE html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title><meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{BASE}/{path}"><link rel="stylesheet" href="style.css?v={CSS_V}"><meta name="theme-color" content="#0b6b5c"><meta http-equiv="Content-Security-Policy" content="{CSP}"><meta name="referrer" content="strict-origin-when-cross-origin"><link rel="icon" type="image/svg+xml" href="favicon.svg"><meta name="google-site-verification" content="PlhDmRV_TQqejadmZ5NQrYWQGm_VfMyyACYR7CYPtB0" />
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:locale" content="es_AR">
{extra_ld}
<!-- ADSENSE: <script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-XXXX" crossorigin="anonymous"></script> -->
</head><body><header><div class="w top"><a class="logo" href="index.html">{LOGO}Calculadoras AR</a>
<nav><a href="aguinaldo.html">Aguinaldo</a><a href="sueldo-neto.html">Sueldo neto</a><a href="dolar-hoy.html">Dólar</a><a href="alquiler-aumento.html">Alquiler</a><a href="index.html">Todas</a></nav></div></header>
<main class="w">{body}</main><footer><div class="w"><p>Las calculadoras son orientativas y no reemplazan el asesoramiento de un abogado laboralista o contador. Se basan en la Ley de Contrato de Trabajo (20.744) y datos públicos (INDEC, BCRA, DolarApi). Todo se calcula en tu navegador: no guardamos ningún dato.</p><p><a href="privacidad.html">Privacidad</a> · © {SITE}</p></div></footer>{script}</body></html>"""

from extra_calcs import add
add(CALCS, calc)
os.makedirs("dist",exist_ok=True)
shutil.copytree("fonts","dist/fonts",dirs_exist_ok=True)
FONTS=open("fonts/fonts.css",encoding="utf-8").read()
open("dist/style.css","w",encoding="utf-8").write(FONTS+CSS)
CSS_V=hashlib.md5((FONTS+CSS).encode()).hexdigest()[:8]
open("dist/favicon.svg","w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32"><rect width="32" height="32" rx="8" fill="#0b6b5c"/><path d="M9 16h14M16 9v14" stroke="#fff" stroke-width="3" stroke-linecap="round"/></svg>')
urls=[""]
for c in CALCS:
    faq_ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in c["faqs"]]},ensure_ascii=False)
    faq_html="<h2>Preguntas frecuentes</h2>"+"".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q,a in c["faqs"])
    card=lambda o:f'<a href="{o["slug"]}.html">{ico(o["slug"])}<strong>{o["h1"]}</strong><span>{o["short"]}</span></a>'
    body=f"""<div class="crumb"><a href="index.html">Inicio</a> / {c['cat']}</div><h1>{c['h1']}</h1><p class="lead">{c['desc']}</p>{ADS}
<div class="tool"><form class="card" id="f">{c['form']}<button type="submit" id="go">Calcular</button></form>
<div class="card" id="res" aria-live="polite">{EMPTY}</div></div>{ADS}<div class="prose">{c['explain']}{faq_html}</div>
<div class="sec"><h2>Otras calculadoras</h2></div><div class="grid">{''.join(card(o) for o in CALCS if o is not c)}</div>"""
    os.makedirs("dist/js",exist_ok=True)
    _js=(f"{JS_COMMON}\n$('f').addEventListener('submit',async(ev)=>{{ev.preventDefault();try{{{c['js']}}}catch(e){{alert('No pudimos obtener los datos. Probá de nuevo en un rato.')}}}});{c['init']}")
    open(f"dist/js/{c['slug']}.js","w",encoding="utf-8").write(_js)
    script=f'<script src="js/{c["slug"]}.js?v={hashlib.md5(_js.encode()).hexdigest()[:8]}" defer></script>'
    open(f"dist/{c['slug']}.html","w",encoding="utf-8").write(page(c["title"],c["desc"],c["slug"]+".html",body,f'<script type="application/ld+json">{faq_ld}</script>',script))
    urls.append(c["slug"]+".html")
from prog import generate
urls+=generate(CALCS,page,ADS,BASE)
cats={}
for c in CALCS: cats.setdefault(c["cat"],[]).append(c)
card=lambda o:f'<a href="{o["slug"]}.html">{ico(o["slug"])}<strong>{o["h1"]}</strong><span>{o["short"]}</span></a>'
home='<section class="hero"><p class="note nm">Gratis · sin registro · datos del día</p><h1>Las cuentas de tu plata, claras.</h1><p class="lead">Sueldo, aguinaldo, despido, dólar, alquiler y plazo fijo con las fórmulas de la ley explicadas y los datos actualizados todos los días.</p><div class="chips" id="chips"><a class="chip" href="dolar-hoy.html"><i></i><span>Dólar blue</span><b>…</b></a><a class="chip" href="dolar-hoy.html"><i></i><span>Oficial</span><b>…</b></a><a class="chip" href="dolar-hoy.html"><i></i><span>MEP</span><b>…</b></a></div></section>'+ADS
for k,v in cats.items():
    home+=f'<div class="sec"><h2>{k}</h2><span>{len(v)} herramientas</span></div><div class="grid">'+"".join(card(c) for c in v)+"</div>"
tabs=[("aguinaldo-por-sueldo","Aguinaldo según tu sueldo","Tabla de montos brutos y netos"),("sueldo-neto-por-sueldo","Sueldo neto según el bruto","Tabla de descuentos"),("dolares-a-pesos","Dólares a pesos","Equivalencias del día")]
home+='<div class="sec"><h2>Tablas rápidas</h2></div><div class="grid">'+"".join(f'<a href="{s}.html">{ico(s)}<strong>{n}</strong><span>{d}</span></a>' for s,n,d in tabs)+'</div>'
os.makedirs("dist/js",exist_ok=True)
open("dist/js/home.js","w",encoding="utf-8").write("""const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
fetch('https://dolarapi.com/v1/dolares').then(r=>r.json()).then(d=>{const g=k=>d.find(x=>x.casa===k);const f=n=>'$'+Math.round(Number(n)||0).toLocaleString('es-AR');
document.getElementById('chips').innerHTML=[['blue','Dólar blue'],['oficial','Oficial'],['bolsa','MEP'],['contadoconliqui','CCL']].map(([k,n])=>{const x=g(k);return x?'<a class="chip" href="dolar-hoy.html"><i></i><span>'+esc(n)+'</span><b>'+esc(f(x.venta))+'</b></a>':''}).join('')}).catch(()=>{});""")
chips='<script src="js/home.js?v='+hashlib.md5(open("dist/js/home.js","rb").read()).hexdigest()[:8]+'" defer></script>'
open("dist/index.html","w",encoding="utf-8").write(page(f"{SITE} de Argentina: sueldo, dólar, alquiler, plazo fijo","Calculadoras gratis de aguinaldo, sueldo neto, indemnización, dólar hoy, alquiler, inflación y plazo fijo, con datos actualizados.","index.html",home,"",chips))
priv="""<div class="crumb"><a href="index.html">Inicio</a> / Privacidad</div><h1>Política de privacidad</h1><p class="lead">Última actualización: 16 de diciembre de 2026.</p>
<div class="prose"><h2>Qué datos tratamos</h2><p>Este sitio <strong>no te pide ni guarda datos personales</strong>: no tiene registro, ni formularios que envíen información, ni cuentas. Los montos y fechas que escribís en las calculadoras se procesan únicamente en tu navegador y no se envían a ningún servidor nuestro.</p>
<h2>Cookies y almacenamiento</h2><p>Hoy el sitio no usa cookies propias ni de seguimiento. Si en el futuro se muestran anuncios (por ejemplo, Google AdSense), Google y sus socios pueden usar cookies para mostrar anuncios; en ese caso vas a ver un aviso para aceptar o rechazar, y podés gestionar tus preferencias en la <a href="https://policies.google.com/technologies/ads?hl=es" rel="noopener noreferrer">página de Google sobre publicidad</a>.</p>
<h2>Servicios de terceros</h2><ul><li><strong>GitHub Pages</strong> aloja el sitio y puede registrar datos técnicos de la visita (como la dirección IP) según su <a href="https://docs.github.com/es/site-policy/privacy-policies/github-general-privacy-statement" rel="noopener noreferrer">política de privacidad</a>.</li><li><strong>DolarApi y ArgentinaDatos:</strong> algunas herramientas (dólar, inflación, plazo fijo, feriados) consultan estas APIs públicas desde tu navegador para traer cotizaciones y datos. Al hacerlo, esos servicios pueden ver tu dirección IP. No les enviamos tus montos ni otros datos.</li></ul>
<p>Las fuentes tipográficas están alojadas en este mismo sitio: no se cargan desde Google.</p>
<h2>Tus derechos</h2><p>La Ley 25.326 de Protección de Datos Personales de Argentina te reconoce derechos de acceso, rectificación y supresión sobre tus datos personales. Como este sitio no recolecta datos personales, no hay información tuya para consultar o borrar. Para cualquier consulta podés abrir un issue en <a href="https://github.com/FacuAva03/calculadoras-laborales/issues" rel="noopener noreferrer">el repositorio del proyecto</a>.</p>
<p class="note">Este texto es informativo y no constituye asesoramiento legal. Si activamos anuncios o analítica, lo vamos a actualizar antes.</p></div>"""
open("dist/privacidad.html","w",encoding="utf-8").write(page("Política de privacidad | "+SITE,"Qué datos trata Calculadoras AR: ninguno personal. Cookies, terceros y derechos (Ley 25.326).","privacidad.html",priv))
urls.append("privacidad.html")
open("dist/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+"".join(f"<url><loc>{BASE}/{u}</loc></url>" for u in urls)+"</urlset>")
open("dist/robots.txt","w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}/sitemap.xml\n")
print("ok",len(urls),"páginas")
