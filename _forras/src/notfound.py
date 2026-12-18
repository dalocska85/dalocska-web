import os
D=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'   # repo gyökere
html='''<!DOCTYPE html>
<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Az oldal nem található – Kiss Lenke Dalocska</title><meta name="robots" content="noindex">
<style>@font-face{font-family:"Bodoni Moda";src:url(/fonts/bodoni-moda.woff) format("woff");font-weight:400 600;font-style:normal;font-display:swap}
@font-face{font-family:"Bodoni Moda";src:url(/fonts/bodoni-moda-italic.woff) format("woff");font-weight:400 600;font-style:italic;font-display:swap}
@font-face{font-family:"Jost";src:url(/fonts/jost.woff) format("woff");font-weight:300 500;font-style:normal;font-display:swap}</style>
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>
:root{--bg:#ebe9e6;--ink:#221d1a;--soft:#65615c;--acc:#8b6a4f;--line:#d5d2cd}
*{box-sizing:border-box}html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:300 17px/1.7 Jost,system-ui,sans-serif;display:flex;flex-direction:column}
header{padding:26px clamp(20px,5vw,64px)}header a{color:var(--ink);text-decoration:none;font:500 22px "Bodoni Moda",serif}
main{flex:1;display:grid;grid-template-columns:1fr 1fr;align-items:center;gap:clamp(32px,6vw,96px);padding:0 clamp(20px,5vw,64px) 48px;max-width:1240px;width:100%;margin:0 auto}
.k{font:400 12px Jost,sans-serif;letter-spacing:.24em;text-transform:uppercase;color:var(--acc);margin:0 0 18px}
h1{font:500 clamp(40px,6vw,76px)/1.05 "Bodoni Moda",serif;margin:0 0 22px}h1 em{color:var(--acc)}
p.l{color:var(--soft);max-width:30em;margin:0 0 34px}
.btn{display:inline-flex;align-items:center;min-height:46px;padding:0 26px;background:var(--ink);color:var(--bg);border:1px solid var(--ink);font:400 15px Jost,sans-serif;letter-spacing:.04em;text-decoration:none;transition:background .25s,border-color .25s}
.btn:hover{background:var(--acc);border-color:var(--acc);color:#fff}
.en{margin:30px 0 0;font-size:14px;color:var(--soft)}.en a{color:var(--soft)}
figure{margin:0;aspect-ratio:4/5;overflow:hidden;max-height:76vh}figure img{width:100%;height:100%;object-fit:cover;object-position:50% 22%;display:block}
@media(max-width:800px){main{grid-template-columns:1fr;padding-top:8px}figure{order:-1;aspect-ratio:4/3}}
</style></head><body>
<header><a href="/">Dalocska</a></header>
<main>
 <div>
  <p class="k">404</p>
  <h1>Ez a kép <em>nem</em> készült el.</h1>
  <p class="l">Az oldal, amit keresel, nem található – lehet, hogy elköltözött, vagy csak elírás történt a címben. A főoldalon minden munkámat megtalálod.</p>
  <a class="btn" href="/">Vissza a főoldalra</a>
  <p class="en">Page not found. <a href="/en/">Go to the English homepage →</a></p>
 </div>
 <figure><img src="/img/zold-kabat.jpg" alt="Portré – zöld kabátos nő"></figure>
</main>
</body></html>'''
open(D+'404.html','w').write(html); print('404 ok')
