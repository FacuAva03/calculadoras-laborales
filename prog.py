import json, html, urllib.request, datetime

def ars(n, dec=0):
    s = f"{n:,.{dec}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return "$" + s

AMOUNTS = [300000,400000,500000,600000,700000,800000,900000,1000000,1100000,1200000,1300000,1400000,1500000,1600000,1700000,1800000,1900000,2000000,2200000,2400000,2600000,2800000,3000000,3500000,4000000,4500000,5000000,6000000,7000000,8000000,10000000]
USD = [1,5,10,20,50,100,200,300,500,1000,1500,2000,3000,5000,10000]

def fetch_dolar():
    import time, os, sys
    for intento in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request("https://dolarapi.com/v1/dolares", headers={"User-Agent":"Mozilla/5.0 (build)"}), timeout=20) as r:
                d = {x["casa"]: x for x in json.load(r)}
            if "oficial" in d and "blue" in d:
                return d
        except Exception as e:
            print("AVISO: intento", intento+1, "falló:", e)
        time.sleep(5*(intento+1))
    if os.environ.get("ALLOW_NO_DOLAR"):
        return None
    # Sin dólar no se despliega: así queda la versión anterior del sitio en vez de borrar las páginas de dólares.
    sys.exit("ERROR: no se pudo traer el dólar; se cancela el build (ALLOW_NO_DOLAR=1 para saltearlo en local).")

def faq(qs):
    ld = json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in qs]}, ensure_ascii=False)
    h = "<h2>Preguntas frecuentes</h2>" + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q,a in qs)
    return h, f'<script type="application/ld+json">{ld}</script>'

def write(path, content):
    open("dist/"+path, "w", encoding="utf-8").write(content)

def neighbors(items, i, fmtf, pref):
    pick = items[max(0,i-3):i] + items[i+1:i+4]
    return '<div class="sec"><h2>Otros montos</h2></div><div class="grid">' + "".join(f'<a href="{pref}{x}.html"><strong>{fmtf(x)}</strong></a>' for x in pick) + "</div>"

def generate(CALCS, page, ADS, BASE):
    out = []
    # ---- Aguinaldo por sueldo ----
    for i, s in enumerate(AMOUNTS):
        slug = f"aguinaldo-de-{s}"
        neto = s/2*0.83
        body = f"""<h1>Aguinaldo de un sueldo de {ars(s)}: cuánto cobrás</h1>
<p class="lead">Si tu mejor sueldo bruto del semestre es de {ars(s)}, tu aguinaldo completo es de <strong>{ars(s/2)}</strong> brutos, aproximadamente <strong>{ars(neto)}</strong> netos después del 17% de descuentos.</p>{ADS}
<div class="card"><table><tr><td>Mejor sueldo del semestre</td><td>{ars(s)}</td></tr><tr><td>Aguinaldo completo (50%)</td><td>{ars(s/2)}</td></tr><tr><td>Descuentos de ley (17%)</td><td>-{ars(s/2*0.17)}</td></tr><tr><td><strong>Aguinaldo neto estimado</strong></td><td><strong>{ars(neto)}</strong></td></tr></table></div>
<h2>Si no trabajaste todo el semestre</h2><table><tr><td>3 meses (aprox. 92 días)</td><td>{ars(s/2*92/184)}</td></tr><tr><td>4 meses (aprox. 123 días)</td><td>{ars(s/2*123/184)}</td></tr><tr><td>5 meses (aprox. 153 días)</td><td>{ars(s/2*153/184)}</td></tr></table>
<p>El aguinaldo es el 50% de la mejor remuneración mensual del semestre y se paga en junio y diciembre. Para tu caso exacto usá la <a href="aguinaldo.html">calculadora de aguinaldo</a>.</p>{neighbors(AMOUNTS,i,ars,"aguinaldo-de-")}
<p><a href="aguinaldo-por-sueldo.html">Ver tabla completa</a></p>"""
        qs = [(f"¿Cuánto es el aguinaldo de {ars(s)}?", f"Es la mitad: {ars(s/2)} brutos y unos {ars(neto)} netos."),("¿Cuándo se paga el aguinaldo?","Hasta el 30 de junio y hasta el 18 de diciembre.")]
        fh, fld = faq(qs)
        write(slug+".html", page(f"Aguinaldo de {ars(s)}: cuánto es bruto y neto", f"Aguinaldo para un sueldo de {ars(s)}: {ars(s/2)} brutos, {ars(neto)} netos. Con proporcionales.", slug+".html", body+fh, fld))
        out.append(slug+".html")
    rows = "".join(f'<tr><td><a href="aguinaldo-de-{s}.html">{ars(s)}</a></td><td>{ars(s/2)}</td><td>{ars(s/2*.83)}</td></tr>' for s in AMOUNTS)
    write("aguinaldo-por-sueldo.html", page("Aguinaldo según tu sueldo: tabla de montos brutos y netos","Tabla de aguinaldo para sueldos de $300.000 a $10.000.000: bruto y neto.","aguinaldo-por-sueldo.html",
        f'<h1>Aguinaldo según tu sueldo</h1><p class="lead">Tabla con el aguinaldo completo bruto y neto. Tocá un monto para ver el detalle.</p>{ADS}<div class="card"><table><tr><td><strong>Sueldo</strong></td><td><strong>Bruto</strong></td><td><strong>Neto</strong></td></tr>{rows}</table></div><p><a href="aguinaldo.html">Ir a la calculadora</a></p>'))
    out.append("aguinaldo-por-sueldo.html")
    # ---- Sueldo neto por bruto ----
    for i, s in enumerate(AMOUNTS):
        slug = f"sueldo-neto-de-{s}"
        neto = s*0.83
        body = f"""<h1>Sueldo bruto de {ars(s)}: cuánto es en mano</h1>
<p class="lead">Con un sueldo bruto de {ars(s)}, el sueldo neto estimado es de <strong>{ars(neto)}</strong> (después del 17% de descuentos de ley).</p>{ADS}
<div class="card"><table><tr><td>Sueldo bruto</td><td>{ars(s)}</td></tr><tr><td>Jubilación (11%)</td><td>-{ars(s*.11)}</td></tr><tr><td>Obra social (3%)</td><td>-{ars(s*.03)}</td></tr><tr><td>PAMI (3%)</td><td>-{ars(s*.03)}</td></tr><tr><td><strong>Neto</strong></td><td><strong>{ars(neto)}</strong></td></tr></table></div>
<p>Si pagás cuota sindical (1% a 3%) cobrás un poco menos, y a sueldos altos puede sumarse Ganancias. Usá la <a href="sueldo-neto.html">calculadora de sueldo neto</a> para incluir el sindicato.</p>
<h2>Y para cobrar {ars(s)} en mano, ¿cuánto tiene que ser el bruto?</h2><p>Aproximadamente {ars(s/0.83)} brutos.</p>{neighbors(AMOUNTS,i,ars,"sueldo-neto-de-")}<p><a href="sueldo-neto-por-sueldo.html">Ver tabla completa</a></p>"""
        qs = [(f"¿Cuánto es {ars(s)} bruto en neto?", f"Alrededor de {ars(neto)} después de jubilación, obra social y PAMI."),("¿Cuánto se descuenta del sueldo?","El 17% base (11% + 3% + 3%), más sindicato si corresponde.")]
        fh, fld = faq(qs)
        write(slug+".html", page(f"Sueldo bruto {ars(s)}: cuánto es neto", f"{ars(s)} brutos son {ars(neto)} netos en Argentina. Detalle de descuentos.", slug+".html", body+fh, fld))
        out.append(slug+".html")
    rows = "".join(f'<tr><td><a href="sueldo-neto-de-{s}.html">{ars(s)}</a></td><td>{ars(s*.83)}</td><td>{ars(s*.17)}</td></tr>' for s in AMOUNTS)
    write("sueldo-neto-por-sueldo.html", page("Sueldo bruto a neto: tabla de descuentos en Argentina","Tabla de sueldo neto según el bruto, de $300.000 a $10.000.000.","sueldo-neto-por-sueldo.html",
        f'<h1>Sueldo bruto a neto</h1><p class="lead">Neto estimado con el 17% de descuentos de ley.</p>{ADS}<div class="card"><table><tr><td><strong>Bruto</strong></td><td><strong>Neto</strong></td><td><strong>Descuento</strong></td></tr>{rows}</table></div><p><a href="sueldo-neto.html">Ir a la calculadora</a></p>'))
    out.append("sueldo-neto-por-sueldo.html")
    # ---- Dólares a pesos (con cotización del build) ----
    d = fetch_dolar()
    if d:
        fecha = datetime.date.today().strftime("%d/%m/%Y")
        for i, n in enumerate(USD):
            slug = f"{n}-dolares-a-pesos"
            def cell(k): 
                x = d.get(k); 
                return f"<tr><td>{x['nombre']}</td><td>{ars(n*x['compra'])}</td></tr>" if x else ""
            blue = d.get("blue", d.get("oficial"))
            body = f"""<h1>{n} dólares a pesos argentinos</h1>
<p class="lead">Según las cotizaciones del {fecha}, {n} dólares equivalen a unos <strong>{ars(n*blue['compra'])}</strong> al dólar {blue['nombre'].lower()}. Los valores se actualizan todos los días.</p>{ADS}
<div class="card"><table>{cell('oficial')}{cell('blue')}{cell('bolsa')}{cell('contadoconliqui')}{cell('tarjeta')}{cell('mayorista')}</table><p class="note">Importes al precio de compra de cada cotización (lo que recibís por vender tus dólares). Cotización del {fecha}. Para el valor en vivo usá el <a href="dolar-hoy.html">conversor de dólar hoy</a>.</p></div>
{neighbors(USD,i,lambda x:f"{x} USD","")}"""
            body = body.replace('href="'+str(USD[max(0,i-3)])+'.html"','href="'+str(USD[max(0,i-3)])+'-dolares-a-pesos.html"')
            # corrige enlaces de vecinos al slug real
            for x in USD: body = body.replace(f'href="{x}.html"', f'href="{x}-dolares-a-pesos.html"')
            fh, fld = faq([(f"¿Cuántos pesos son {n} dólares?", f"Al {fecha}, unos {ars(n*blue['compra'])} al dólar {blue['nombre'].lower()} y {ars(n*d['oficial']['compra'])} al oficial."),("¿Cada cuánto cambia?","Todos los días. Esta página se regenera diariamente.")])
            write(slug+".html", page(f"{n} dólares a pesos hoy ({fecha})", f"{n} USD a pesos argentinos con dólar oficial, blue, MEP y tarjeta. Cotización del {fecha}.", slug+".html", body+fh, fld))
            out.append(slug+".html")
        rows = "".join(f'<tr><td><a href="{n}-dolares-a-pesos.html">{n} USD</a></td><td>{ars(n*d["oficial"]["compra"])}</td><td>{ars(n*d.get("blue",d["oficial"])["compra"])}</td></tr>' for n in USD)
        write("dolares-a-pesos.html", page("Dólares a pesos: tabla de equivalencias de hoy","Cuántos pesos son 1, 10, 100, 1000 dólares con el oficial y el blue de hoy.","dolares-a-pesos.html",
            f'<h1>Dólares a pesos: equivalencias de hoy</h1><p class="lead">Cotización del {fecha}.</p>{ADS}<div class="card"><table><tr><td><strong>Dólares</strong></td><td><strong>Oficial</strong></td><td><strong>Blue</strong></td></tr>{rows}</table></div><p><a href="dolar-hoy.html">Conversor en vivo</a></p>'))
        out.append("dolares-a-pesos.html")
    return out
