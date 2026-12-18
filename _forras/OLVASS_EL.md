# dalocska.hu – a honlap forrása és átadási jegyzet

Ez a mappa a dalocska.hu honlap **forráskódja**. Ebből készül minden, ami élesben látszik.
Ha egy új Claude-beszélgetésben szeretnéd szerkeszteni az oldalt, ezt a fájlt add oda neki elsőként.

---

## Kinek szól ez a jegyzet?

**Lenkének:** az alábbi első két rész elég. A többi technikai leírás Claude-nak (vagy bármely fejlesztőnek) szól.

**Claude-nak / fejlesztőnek:** olvasd végig, mielőtt bármit módosítasz. Kérlek, a felhasználóval magyarul beszélj, egyszerűen, szakzsargon nélkül.

---

## 1. Hogyan működik az oldal (röviden)

```
GitHub (dalocska85/dalocska-web, main ág)
   │  minden mentés / feltöltés után automatikusan
   ▼
Cloudflare Pages (projekt: dalocska-web) ──► https://dalocska.hu
```

- **Domain:** a Tárhely.eu-nál van regisztrálva, a DNS a Cloudflare-en (ingyenes csomag).
- **Admin felület:** https://dalocska.hu/admin (Sveltia CMS). Belépés GitHub-tokennel – a tokent soha ne add oda senkinek, Claude-nak sem.
- **E-mail:** hello@dalocska.hu (iCloud+ saját domain).
- **Űrlap:** Web3Forms küldi az ajánlatkéréseket a hello@ címre.
- **Látogatottság:** Cloudflare → Web Analytics → `dalocska-web.pages.dev (+2)`.

## 2. Hogyan kerül fel egy módosítás (a megszokott menet)

1. Claude elkészíti a módosított fájlokat, és ad egy **zip**-et.
2. Kicsomagolod.
3. GitHubon: `dalocska-web` → **Add file → Upload files** → behúzod a kicsomagolt mappa **teljes tartalmát** (a mappákat is) → **Commit changes**.
4. 1–2 perc múlva élesben van. Ha a böngésző a régit mutatja: Ctrl+F5.

A képeket, szövegeket, portfóliót, partnereket továbbra is az **admin felületen** szerkeszted – ahhoz nem kell Claude.

---

## 3. Technikai leírás (Claude / fejlesztő)

### Mappaszerkezet (a repo gyökerében)

| Hely | Mi ez | Ki szerkeszti |
|---|---|---|
| `_forras/src/index.tpl.html` | a főoldal sablonja (HU+EN egyben) | kód |
| `_forras/build.py` | sablonból legyártja: `index.html`, `en/index.html`, `sitemap.xml` | kód |
| `_forras/src/legal.py` | legyártja: `impresszum/index.html`, `adatkezeles/index.html` | kód |
| `_forras/src/notfound.py` | legyártja: `404.html` | kód |
| `_forras/src/hogyan-dolgozom-mentes.html` | elmentett, **nem élő** „Hogyan dolgozom” szekció (később GYIK-be kerülhet) | – |
| `data/*.json`, `data/portfolio/*.json` | szövegek, oldalképek, partnerek, videó, portfólió | **az admin (CMS)** |
| `admin/config.yml`, `admin/index.html` | Sveltia CMS beállítás | kód |
| `img/`, `video/` | feltöltött képek, videók (a CMS ide tölt: webp, max. 1600 px) | CMS |
| `fonts/` | saját tárhelyen lévő betűk (Bodoni Moda + italic, Jost; WOFF, latin+latin-ext subset), OFL licenc mellette | – |
| `favicon.ico`, `favicon.svg`, `apple-touch-icon.png` | ikon: krém Bodoni „D” grafit (#1b1a19) alapon | – |

Generált (ne kézzel szerkeszd): `index.html`, `en/index.html`, `sitemap.xml`, `impresszum/`, `adatkezeles/`, `404.html`.

### Építés

```bash
python3 _forras/build.py          # index.html, en/index.html, sitemap.xml
python3 _forras/src/legal.py      # impresszum/, adatkezeles/
python3 _forras/src/notfound.py   # 404.html
```
A szkriptek a saját helyükből számolják az útvonalat: a `data/`-t a repo gyökeréből olvassák, és oda írják a kimenetet. Csak Python 3 standard könyvtár kell.

### ARANYSZABÁLYOK

1. **A `data/` mappát SOHA ne töltsd fel / írd felül kódmódosításkor.** Azt Lenke az adminban szerkeszti. Építés előtt mindig a GitHubon lévő friss `data/` legyen meg (pl. `https://raw.githubusercontent.com/dalocska85/dalocska-web/main/data/...`), mert a build beágyazza fallbacknek.
2. A zipbe csak a ténylegesen megváltozott, **generált** fájlokat tedd (+ a `_forras/`-t, ha a forrás változott), hogy a forrás és az élő oldal együtt maradjon.
3. Minden vizuális változtatásnál előbb **előnézetet** mutass (képernyőkép asztali + mobil nézetben), Lenke jóváhagyása után csomagolj.
4. Jelszót, tokent soha ne kérj; belépést Lenke maga végez.
5. Ingyenes Cloudflare-keret: havi 500 build – bőven elég, de ne commitolj feleslegesen.

### Sablon-szintaxis (`index.tpl.html`)

- `[[magyar||angol]]` – nyelvi változat. **Figyelem:** a regex mohó-kerülő, de JS-kódban ne írj egymás után `[[` és `||` karaktereket (pl. tömbök tömbje: írd `[ [ ... ] ]` szóközzel).
- `{{R}}` gyökér-előtag (HU: üres, EN: `../`), `{{LANG}}`, `{{PATH}}`, `{{CUR_HU}}`/`{{CUR_EN}}`, `{{JSONLD}}` (ProfessionalService schema, build.py-ban), `{{FALLBACK}}` (a `data/` beágyazva, ha a fetch elhasal).
- A build hibát dob, ha marad `[[` vagy `{{` a kimenetben.

### Fontos működési részletek

- **Portfólió:** `data/portfolio/{portre,divat,brand,gasztro,event,video}.json`, elemenként: `kep, ugyfel, kiemelt_hely, fokusz (auto/fent/kozep/lent), alt_hu, alt_en` (+ `video`, `video_link` a videóknál). Alapnézet a „Kiemelt munkák” (`kiemelt_hely` szerint), videók csak a „Videó” szűrőben. Magazin-rács (g-a…g-d minták), mobilon 2 oszlop, minden 3. elem teljes szélességű.
- **Űrlap:** Web3Forms (a kulcs a HTML-ben van, ez nyilvános kulcs). Spamvédelem: rejtett `weboldal_cim` honeypot (kitöltve → hamis „köszönöm”, nem küld) + 4 mp minimum az oldalbetöltés óta. Linkeket **szándékosan nem** tiltunk.
- **Partnerlista:** Jost, nagybetű, ritkított (letter-spacing .22em), 12 px; a „Akikkel dolgoztam” felirat szándékosan visszafogott.
- **Szolgáltatás-képek:** asztalon 3:4 álló, mobilon 4:3 fekvő keret, `object-position: 50% 22%`. Lenke fekvő képekre fogja cserélni őket.
- **Kapcsolat rész:** e-mail, helyszín, alatta Instagram / Facebook / TikTok ikonok (`.soc`, Simple Icons útvonalak). Lábléc: © + Impresszum + Adatkezelés.
- **Betűk:** nincs Google Fonts (adatvédelmi okból kivettük, a tájékoztatóból is). Ha új betűvastagság kell, azt a `fonts/` fájlokból kell újragenerálni (fontTools: instancer + subset, WOFF).
- **Analitika:** Cloudflare Web Analytics, a Pages automatikusan injektálja – nem kell kódot hozzáadni.

### Vállalkozói adatok (impresszum)

Kiss Lenke Dorottya egyéni vállalkozó · 1087 Budapest, Százados út 3–13. 13. ajtó · nyilvántartási szám: 59346067 (NAV) · adószám: 90193000-1-42 · hello@dalocska.hu

### Közösségi oldalak

- Instagram: https://www.instagram.com/dalocskagraphy/
- Facebook: https://www.facebook.com/dalocska/
- TikTok: https://www.tiktok.com/@dalocskagraphy

### Nyitott / későbbre hagyott ötletek

- GYIK (a mentett „Hogyan dolgozom” szöveg ide kerülhet: e-mail/online egyeztetés → ajánlat, írásos visszaigazolás → fotózás, válogatás egyeztetés kérdése → átadás kb. 2 hét, sürgősen előzetes egyeztetéssel 3–4 nap).
- Ügyfélvélemények, esettanulmányok – Lenke egyelőre nem kéri.
- Az impresszum / adatkezelés angol változata (most az EN oldal is a magyarra linkel).
- Premiere export-tanács a néma loop videókhoz (portfólió: rövid MP4, < 10 MB; Cloudflare fájlkorlát ~25 MB).
