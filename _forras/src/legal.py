# Generates /impresszum/ and /adatkezeles/ pages in the site's style.
import os
D=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))+'/'   # repo gyökere
import os
CSS='''<style>@font-face{font-family:"Bodoni Moda";src:url(/fonts/bodoni-moda.woff) format("woff");font-weight:400 600;font-style:normal;font-display:swap}
@font-face{font-family:"Bodoni Moda";src:url(/fonts/bodoni-moda-italic.woff) format("woff");font-weight:400 600;font-style:italic;font-display:swap}
@font-face{font-family:"Jost";src:url(/fonts/jost.woff) format("woff");font-weight:300 500;font-style:normal;font-display:swap}</style>
<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<style>
:root{color-scheme:light;--bg:#ebe9e6;--ink:#221d1a;--soft:#65615c;--line:#d5d2cd;--acc:#8b6a4f}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--ink);font:300 15px/1.7 Jost,system-ui,sans-serif}
.wrap{max-width:720px;margin:0 auto;padding:0 24px}
header{padding:28px 0;border-bottom:1px solid var(--line)}header .wrap{display:flex;justify-content:space-between;align-items:baseline;max-width:1100px}
header a{color:var(--ink);text-decoration:none}.brand{font:500 20px "Bodoni Moda",serif}.back{font-size:14px;color:var(--soft)!important}
main{padding:52px 0 72px}
h1{font:500 clamp(30px,4vw,40px)/1.15 "Bodoni Moda",serif;margin:0 0 12px}
.upd{color:var(--soft);font-size:13px;margin:0 0 36px}
h2{font:500 20px/1.3 "Bodoni Moda",serif;margin:36px 0 10px}
h3{font-weight:500;font-size:15px;margin:22px 0 4px}
p,li{margin:0 0 12px}ul{padding-left:20px}
a{color:var(--acc)}
dl{display:grid;grid-template-columns:minmax(140px,auto) 1fr;gap:4px 24px;margin:0 0 12px}dt{color:var(--soft)}dd{margin:0}
.ph{background:#f3e3b5;padding:0 4px}
footer{border-top:1px solid var(--line);padding:32px 0 44px;font-size:14px;color:var(--soft)}footer .wrap{display:flex;justify-content:space-between;flex-wrap:wrap;gap:12px;max-width:1100px}footer a{color:var(--soft)}
@media(max-width:600px){dl{grid-template-columns:1fr;gap:2px}dd{margin-bottom:8px}}
</style>'''
def page(slug,title,desc,body):
    return f'''<!DOCTYPE html>
<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} – Kiss Lenke Dalocska</title><meta name="description" content="{desc}"><meta name="robots" content="noindex,follow">
<link rel="canonical" href="https://dalocska.hu/{slug}/">
{CSS}</head><body>
<header><div class="wrap"><a class="brand" href="../">Kiss Lenke Dalocska</a><a class="back" href="../">← Vissza a főoldalra</a></div></header>
<main><div class="wrap">{body}</div></main>
<footer><div class="wrap"><span>© 2026 Kiss Lenke Dalocska Photography</span><span><a href="../impresszum/">Impresszum</a> · <a href="../adatkezeles/">Adatkezelési tájékoztató</a></span></div></footer>
</body></html>'''
P=lambda t:f'<span class="ph">{t}</span>'
NEV='Kiss Lenke Dorottya egyéni vállalkozó'
SZEKHELY='1087 Budapest, Százados út 3–13. 13. ajtó'; ADO='90193000-1-42'; EVSZ='59346067'
impr=f'''<h1>Impresszum</h1><p class="upd">Hatályos: 2026. december 9.</p>
<h2>A szolgáltató adatai</h2>
<dl><dt>Név</dt><dd>{NEV}</dd><dt>Márkanév</dt><dd>Dalocska Photography</dd><dt>Székhely</dt><dd>{SZEKHELY}</dd>
<dt>Nyilvántartási szám</dt><dd>{EVSZ}</dd><dt>Nyilvántartó hatóság</dt><dd>Nemzeti Adó- és Vámhivatal (NAV)</dd>
<dt>Adószám</dt><dd>{ADO}</dd><dt>E-mail</dt><dd><a href="mailto:hello@dalocska.hu">hello@dalocska.hu</a></dd><dt>Weboldal</dt><dd>https://dalocska.hu</dd></dl>
<h2>Tárhelyszolgáltató</h2>
<dl><dt>Név</dt><dd>Cloudflare, Inc.</dd><dt>Cím</dt><dd>101 Townsend St., San Francisco, CA 94107, USA</dd><dt>Weboldal</dt><dd><a href="https://www.cloudflare.com">www.cloudflare.com</a></dd></dl>
<h2>Szerzői jogok</h2>
<p>A weboldalon szereplő fényképek és videók Kiss Lenke Dorottya (Dalocska) szerzői művei, ezeket a szerzői jogról szóló 1999. évi LXXVI. törvény védi. A képek és videók – egészben vagy részben – kizárólag a szerző előzetes írásos engedélyével másolhatók, terjeszthetők vagy használhatók fel, ideértve a közösségi médiát és a mesterséges intelligencia tanítását is.</p>
<p>Ha egy képet szeretnél felhasználni, írj a <a href="mailto:hello@dalocska.hu">hello@dalocska.hu</a> címre.</p>'''
adat=f'''<h1>Adatkezelési tájékoztató</h1><p class="upd">Hatályos: 2026. december 9.</p>
<p>Ez a tájékoztató elmondja, milyen személyes adatokat kezelek, amikor felkeresed a dalocska.hu oldalt vagy kapcsolatba lépsz velem, mire használom ezeket, és milyen jogaid vannak. Az adatkezelés az Európai Unió általános adatvédelmi rendelete (GDPR, 2016/679/EU rendelet) és az információs önrendelkezési jogról szóló 2011. évi CXII. törvény alapján történik.</p>
<h2>1. Az adatkezelő</h2>
<dl><dt>Név</dt><dd>{NEV}</dd><dt>Székhely</dt><dd>{SZEKHELY}</dd><dt>Adószám</dt><dd>{ADO}</dd><dt>E-mail</dt><dd><a href="mailto:hello@dalocska.hu">hello@dalocska.hu</a></dd></dl>
<p>Adatvédelmi tisztviselő kijelölésére nem vagyok köteles.</p>
<h2>2. Ajánlatkérés és kapcsolatfelvétel</h2>
<p>Amikor kitöltöd az oldalon az ajánlatkérő űrlapot, vagy e-mailt írsz nekem, az alábbi adatokat kezelem.</p>
<dl><dt>Kezelt adatok</dt><dd>név, e-mail-cím, a választott szolgáltatás, a tervezett időpont (ha megadod), az üzenet tartalma és az abban általad megadott további adatok</dd>
<dt>Cél</dt><dd>a kérdésed megválaszolása, ajánlat készítése, a fotózás vagy videózás egyeztetése</dd>
<dt>Jogalap</dt><dd>a szerződés megkötését megelőzően, a te kérésedre tett lépések (GDPR 6. cikk (1) bekezdés b) pont)</dd>
<dt>Időtartam</dt><dd>ha nem jön létre megbízás, az utolsó üzenetváltástól számított legfeljebb 1 évig; ha létrejön, a megbízás teljesítéséig, a számviteli bizonylatokat pedig a számvitelről szóló 2000. évi C. törvény szerint 8 évig őrzöm meg</dd></dl>
<p>Az adatok megadása önkéntes, de nélkülük nem tudok válaszolni a megkeresésedre.</p>
<h2>3. A weboldal látogatása</h2>
<h3>Sütik</h3>
<p>Az oldal nem használ hirdetési, követő vagy elemző sütiket, ezért nem kérek hozzájárulást sütikhez.</p>
<h3>Látogatottsági statisztika</h3>
<p>A látogatottságot a Cloudflare Web Analytics szolgáltatással mérem. Ez nem használ sütiket, és a Cloudflare tájékoztatása szerint nem gyűjt személyes adatot a látogatókról: csak összesített adatokat látok (például oldalmegtekintések száma, országok, eszköztípusok, betöltési sebesség).</p>
<h3>Technikai adatok</h3>
<p>Az oldal kiszolgálásakor a tárhelyszolgáltató (Cloudflare) a böngésződ által küldött technikai adatokat – például IP-címet, böngésző típusát – automatikusan kezeli az oldal megjelenítéséhez és biztonságos működéséhez. Jogalap: jogos érdek az oldal működtetéséhez és védelméhez (GDPR 6. cikk (1) bekezdés f) pont).</p>
<h2>4. Adatfeldolgozók és címzettek</h2>
<p>Az adataidat nem adom el és nem adom át harmadik félnek marketing célra. Az oldal és a levelezés működéséhez az alábbi szolgáltatókat veszem igénybe:</p>
<ul>
<li><strong>Web3Forms</strong> (üzemeltető: Web3Creative, India) – az űrlapon küldött üzenet továbbítása e-mailben. Az EGT-n kívüli adattovábbítás az Európai Bizottság általános szerződési feltételei (SCC) alapján történik.</li>
<li><strong>Apple Distribution International Ltd.</strong> (Hollyhill Industrial Estate, Hollyhill, Cork, Írország) – e-mail-fiók (iCloud) a hello@dalocska.hu címhez.</li>
<li><strong>Cloudflare, Inc.</strong> (101 Townsend St., San Francisco, CA 94107, USA) – tárhely, tartalomkiszolgálás, biztonság és látogatottsági statisztika.</li>
</ul>
<p>Az amerikai szolgáltatók esetében az adattovábbítás az EU–USA adatvédelmi keretrendszer (Data Privacy Framework) vagy az Európai Bizottság általános szerződési feltételei alapján történik.</p>
<h2>5. Adatbiztonság</h2>
<p>Az oldal titkosított (HTTPS) kapcsolaton keresztül érhető el. A beérkező üzeneteket jelszóval védett fiókban tárolom, és csak én férek hozzájuk.</p>
<h2>6. A jogaid</h2>
<p>Bármikor kérheted, hogy:</p>
<ul><li>tájékoztassalak arról, milyen adatokat kezelek rólad (hozzáférés),</li><li>javítsam a pontatlan adatokat (helyesbítés),</li><li>töröljem az adataidat (törlés),</li><li>korlátozzam az adatkezelést (korlátozás),</li><li>az adataidat géppel olvasható formában megkapd (adathordozhatóság),</li><li>tiltakozz a jogos érdeken alapuló adatkezelés ellen (tiltakozás).</li></ul>
<p>Kérésedet a <a href="mailto:hello@dalocska.hu">hello@dalocska.hu</a> címre küldheted, és legkésőbb egy hónapon belül válaszolok.</p>
<h2>7. Jogorvoslat</h2>
<p>Ha úgy érzed, hogy megsértettem a személyes adataidhoz fűződő jogaidat, kérlek, először írj nekem, hogy rendezhessük. Panaszt tehetsz a Nemzeti Adatvédelmi és Információszabadság Hatóságnál is:</p>
<dl><dt>Cím</dt><dd>1055 Budapest, Falk Miksa utca 9–11.</dd><dt>Postacím</dt><dd>1363 Budapest, Pf. 9.</dd><dt>Telefon</dt><dd>+36 1 391 1400</dd><dt>E-mail</dt><dd>ugyfelszolgalat@naih.hu</dd><dt>Weboldal</dt><dd><a href="https://naih.hu">naih.hu</a></dd></dl>
<p>Emellett bírósághoz is fordulhatsz; a pert a lakóhelyed vagy tartózkodási helyed szerinti törvényszék előtt is megindíthatod.</p>
<h2>8. Módosítás</h2>
<p>Ezt a tájékoztatót szükség esetén frissítem; a mindenkori változat ezen az oldalon olvasható.</p>'''
for slug,t,dsc,b in [('impresszum','Impresszum','A dalocska.hu üzemeltetőjének adatai.',impr),('adatkezeles','Adatkezelési tájékoztató','Hogyan kezeli a dalocska.hu a személyes adatokat.',adat)]:
    os.makedirs(D+slug,exist_ok=True); open(D+slug+'/index.html','w').write(page(slug,t,dsc,b))
print('legal ok')
