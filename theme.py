CSS = """
:root{--bg:#fbfaf7;--surf:#fff;--ink:#16181d;--mut:#6b7078;--line:#e8e6df;--acc:#0b6b5c;--acc-ink:#fff;--acc-soft:#e6f2ef;--shadow:0 1px 2px rgba(20,20,10,.04),0 8px 28px -12px rgba(20,20,10,.12);--r:16px}
@media(prefers-color-scheme:dark){:root{--bg:#0d0f12;--surf:#15181d;--ink:#eceae4;--mut:#8b9098;--line:#262a31;--acc:#4fd1b5;--acc-ink:#06201b;--acc-soft:#10282a;--shadow:0 1px 2px rgba(0,0,0,.4),0 12px 32px -14px rgba(0,0,0,.6)}}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;font:16px/1.65 "Inter",ui-sans-serif,system-ui,"Segoe UI",Roboto,sans-serif;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}
a{color:var(--acc);text-underline-offset:3px}
.w{max-width:1040px;margin:0 auto;padding:0 24px}
header{position:sticky;top:0;z-index:10;background:color-mix(in srgb,var(--bg) 82%,transparent);backdrop-filter:saturate(1.4) blur(14px);border-bottom:1px solid var(--line)}
.top{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-weight:700;letter-spacing:-.01em}
.mark{width:28px;height:28px;border-radius:8px;background:var(--acc);display:grid;place-items:center}.mark svg{width:16px;height:16px;stroke:var(--acc-ink)}
nav{display:flex;gap:4px}nav a{padding:7px 12px;border-radius:999px;text-decoration:none;font-size:.9rem;color:var(--mut);transition:.15s}
nav a:hover{background:var(--acc-soft);color:var(--acc)}
@media(max-width:720px){nav a:nth-child(n+3):not(:last-child){display:none}}
h1,h2,h3{font-family:"Fraunces","Iowan Old Style","Palatino Linotype",Georgia,serif;letter-spacing:-.02em;font-weight:600;line-height:1.15}
h1{font-size:clamp(2rem,4.6vw,3rem);margin:44px 0 12px;max-width:18ch}
h2{font-size:1.5rem;margin:56px 0 14px}
.lead{font-size:1.15rem;color:var(--mut);max-width:60ch;margin:0 0 6px}
.crumb{margin-top:30px;font-size:.85rem;color:var(--mut)}.crumb a{color:var(--mut);text-decoration:none}.crumb a:hover{color:var(--acc)}
.hero{padding:34px 0 8px}.hero h1{max-width:16ch;font-size:clamp(2.4rem,6vw,4rem);margin-top:30px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}
.chip{display:flex;align-items:baseline;gap:8px;background:var(--surf);border:1px solid var(--line);border-radius:999px;padding:8px 16px;font-size:.88rem;box-shadow:var(--shadow);text-decoration:none;color:var(--ink)}
.chip b{font-variant-numeric:tabular-nums;font-size:1rem}.chip span{color:var(--mut)}
.chip i{width:7px;height:7px;border-radius:50%;background:#2fbf71;align-self:center;box-shadow:0 0 0 3px rgba(47,191,113,.2)}
.tool{display:grid;grid-template-columns:1.05fr .95fr;gap:20px;align-items:start;margin-top:28px}
@media(max-width:820px){.tool{grid-template-columns:1fr}}
.card{background:var(--surf);border:1px solid var(--line);border-radius:var(--r);padding:26px;box-shadow:var(--shadow);margin:0}
.tool .card:last-child{position:sticky;top:84px}
label{display:block;font-weight:600;font-size:.82rem;color:var(--mut);margin:16px 0 6px;letter-spacing:.01em}
label:first-child{margin-top:0}
input,select{width:100%;padding:12px 14px;border:1px solid var(--line);border-radius:12px;font:inherit;font-size:1rem;background:var(--bg);color:var(--ink);transition:border .15s,box-shadow .15s;appearance:none}
select{background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8' fill='none' stroke='%236b7078' stroke-width='2'%3E%3Cpath d='M1 1l5 5 5-5'/%3E%3C/svg%3E");background-repeat:no-repeat;background-position:right 14px center;padding-right:38px}
input:focus,select:focus{outline:0;border-color:var(--acc);box-shadow:0 0 0 4px var(--acc-soft)}
.row{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:560px){.row{grid-template-columns:1fr}}
button{margin-top:22px;width:100%;background:var(--acc);color:var(--acc-ink);border:0;border-radius:12px;padding:14px 22px;font:inherit;font-weight:650;cursor:pointer;transition:transform .1s,filter .15s}
button:hover{filter:brightness(1.08)}button:active{transform:scale(.99)}
.empty{color:var(--mut);text-align:center;padding:38px 10px;font-size:.95rem}
.empty svg{width:36px;height:36px;stroke:var(--line);margin-bottom:10px}
.big{font-family:"Fraunces",Georgia,serif;font-size:clamp(2rem,4vw,2.7rem);font-weight:600;letter-spacing:-.02em;color:var(--acc);line-height:1.1;margin:6px 0 14px;font-variant-numeric:tabular-nums}
.note{font-size:.85rem;color:var(--mut)}.nm{margin:0}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
td{padding:11px 2px;border-bottom:1px solid var(--line);font-size:.95rem}td:last-child{text-align:right;font-weight:550}tr:last-child td{border-bottom:0}
.card table{margin:0}
.prose{max-width:68ch}.prose p,.prose li{color:color-mix(in srgb,var(--ink) 86%,var(--bg))}.prose ul{padding-left:1.2em}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.grid a{display:block;background:var(--surf);border:1px solid var(--line);border-radius:var(--r);padding:20px;text-decoration:none;color:var(--ink);transition:.18s}
.grid a:hover{border-color:var(--acc);transform:translateY(-2px);box-shadow:var(--shadow)}
.grid strong{display:block;font-size:1rem;line-height:1.3;margin-bottom:4px}.grid span{color:var(--mut);font-size:.88rem;line-height:1.45;display:block}
.ico{width:38px;height:38px;border-radius:11px;background:var(--acc-soft);display:grid;place-items:center;margin-bottom:14px}.ico svg{width:20px;height:20px;stroke:var(--acc)}
.sec{display:flex;align-items:baseline;justify-content:space-between;margin:56px 0 16px}.sec h2{margin:0}.sec span{color:var(--mut);font-size:.88rem}
.ad{min-height:0;margin:0}
details{border-bottom:1px solid var(--line);padding:14px 0}summary{cursor:pointer;font-weight:600;list-style:none;display:flex;justify-content:space-between;gap:14px}
summary::after{content:"+";color:var(--mut);font-weight:400;font-size:1.3rem;line-height:1}details[open] summary::after{content:"–"}
details p{margin:10px 0 0;color:var(--mut)}
.callegend{display:flex;flex-wrap:wrap;gap:8px 18px;margin:0 0 12px;font-size:.85rem;color:var(--mut)}
.k{display:inline-block;width:13px;height:13px;border-radius:4px;margin-right:6px;vertical-align:-2px}
.k.ina,button.d.ina{background:var(--acc);color:var(--acc-ink)}
.k.tra,button.d.tra{background:#d98324;color:#fff}
.k.pue,button.d.pue{background:var(--acc-soft);color:var(--acc);box-shadow:inset 0 0 0 1.5px var(--acc)}
.k.hoy{box-shadow:inset 0 0 0 2px var(--ink)}
.calinfo{background:var(--surf);border:1px solid var(--line);border-radius:12px;padding:13px 16px;margin:0 0 18px;font-size:.92rem;min-height:48px}
.calgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
@media(max-width:900px){.calgrid{grid-template-columns:repeat(2,1fr)}}@media(max-width:560px){.calgrid{grid-template-columns:1fr}}
.month{background:var(--surf);border:1px solid var(--line);border-radius:var(--r);padding:16px 16px 14px}
.month h3{margin:0 0 10px;font-size:1.05rem}
.wd,.days{display:grid;grid-template-columns:repeat(7,1fr);gap:3px;text-align:center}
.wd b{font-size:.68rem;color:var(--mut);font-weight:600;padding-bottom:4px}
.d{aspect-ratio:1;display:grid;place-items:center;font-size:.82rem;border-radius:8px;background:none;color:var(--ink);font-variant-numeric:tabular-nums}
.d.we{color:var(--mut)}.d.e{visibility:hidden}.d.hoy{box-shadow:inset 0 0 0 2px var(--ink);font-weight:700}
button.d{margin:0;width:auto;padding:0;border:0;font:inherit;font-size:.82rem;font-weight:700;cursor:pointer;border-radius:8px}
button.d.hoy{box-shadow:inset 0 0 0 2px var(--ink)}
footer{margin:80px 0 0;border-top:1px solid var(--line);padding:30px 0 50px;color:var(--mut);font-size:.84rem}
footer p{max-width:70ch;margin:0 0 8px}
"""
ICONS = {
 "aguinaldo":'<path d="M20 12v9H4v-9M2 7h20v5H2zM12 21V7M12 7H7.5a2.5 2.5 0 110-5C11 2 12 7 12 7zm0 0h4.5a2.5 2.5 0 100-5C13 2 12 7 12 7z"/>',
 "vacaciones":'<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
 "indemnizacion-despido":'<rect x="2" y="7" width="20" height="14" rx="2"/><path d="M16 7V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v2M2 13h20"/>',
 "horas-extras":'<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
 "sueldo-neto":'<path d="M3 7a2 2 0 012-2h14a2 2 0 012 2v10a2 2 0 01-2 2H5a2 2 0 01-2-2zM3 10h18M16 15h2"/>',
 "feriados":'<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
 "dolar-hoy":'<path d="M12 2v20M17 6.5C16 5.3 14.2 4.5 12 4.5c-2.8 0-4.5 1.3-4.5 3.2 0 4.3 9 2.3 9 6.6 0 2-1.9 3.2-4.5 3.2-2.3 0-4.2-.8-5.2-2.2"/>',
 "inflacion-actualizar-monto":'<path d="M3 17l6-6 4 4 8-8M15 7h6v6"/>',
 "alquiler-aumento":'<path d="M3 11l9-8 9 8M5 10v10h14V10M10 20v-6h4v6"/>',
 "plazo-fijo":'<path d="M3 21h18M5 21V10M19 21V10M9 21V10M15 21V10M2 10l10-7 10 7z"/>',
 "calculadora-iva":'<path d="M19 5L5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
}
DEF_ICON='<rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/>'
def ico(slug): return f'<div class="ico"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{ICONS.get(slug,DEF_ICON)}</svg></div>'
LOGO='<span class="mark"><svg viewBox="0 0 24 24" fill="none" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M12 5v14"/></svg></span>'
EMPTY='<div class="empty"><svg viewBox="0 0 24 24" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><rect x="4" y="3" width="16" height="18" rx="2"/><path d="M8 7h8M8 12h2M14 12h2M8 16h2M14 16h2"/></svg><br>Completá los datos y tocá <strong>Calcular</strong>.<br>El resultado aparece acá.</div>'
