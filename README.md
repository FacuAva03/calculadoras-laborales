# Calculadoras de Argentina (hub automático)
Sitio estático: 11 herramientas + ~80 páginas generadas (aguinaldo/sueldo neto por monto, dólares a pesos).
`python build.py` -> `dist/` · `node test.js` verifica fórmulas · preview "calculadoras" :8773.
Se reconstruye solo todos los días con GitHub Actions (`.github/workflows/deploy.yml`): trae el dólar del día y republica.
Las herramientas en vivo (dólar, IPC, plazo fijo, feriados) consultan DolarApi y ArgentinaDatos desde el navegador del visitante.

## Pasos de Facundo (una sola vez, ~15 min)
1. GitHub: crear repo público vacío `calculadoras-laborales` (cuenta facuava03).
2. En esta carpeta: `git init`, `git add .`, `git commit -m "sitio"`, `git branch -M main`, `git remote add origin https://github.com/facuava03/calculadoras-laborales.git`, `git push -u origin main`.
3. Repo > Settings > Pages > Source: **GitHub Actions**. Esperar el primer deploy (pestaña Actions).
4. Google Search Console: agregar la URL y enviar `/sitemap.xml`.
5. Cuando haya algo de tráfico (semanas): solicitar Google AdSense y pegar el script (ver comentario ADSENSE en build.py) y los bloques en `ADS`.
Dominio propio (opcional): comprarlo, apuntarlo en Settings > Pages y definir la variable de repo `BASE_URL`.

## Mantenimiento
Casi nulo. Revisar una vez al año: aportes (17%), topes de indemnización. Agregar herramientas = una entrada en `CALCS`/`extra_calcs.py`.

## Seguridad (ver SEGURIDAD.md local, no versionado)
- CSP estricta por meta (script-src 'self', connect-src solo DolarApi y ArgentinaDatos). **Al activar AdSense** hay que ampliarla en `CSP` de build.py (pagead2.googlesyndication.com, googleads.g.doubleclick.net, tpc.googlesyndication.com, etc.) y agregar el aviso de cookies.
- Todo dato externo se escapa con `esc()` antes de usar innerHTML. `node test_xss.js` lo verifica; corre en cada deploy.
- Fuentes autoalojadas en `fonts/`. Acciones de GitHub fijadas por SHA + Dependabot.
- Si el dólar no se puede traer, el build falla a propósito (queda la versión anterior). `ALLOW_NO_DOLAR=1` lo saltea en local.
- Un job "keepalive" evita que GitHub apague el deploy diario por inactividad.
