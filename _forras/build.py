import re,json,sys
import os
F=os.path.dirname(os.path.abspath(__file__))+'/'   # _forras/
D=os.path.dirname(F.rstrip('/'))+'/'               # repo gyökere: ide épül a kimenet, innen jön a data/
tpl=open(F+'src/index.tpl.html').read()
fb={k:json.load(open(D+f'data/{k}.json')) for k in ['szovegek','oldalkepek','partnerek','video']}
fb['portfolio']={c:json.load(open(D+f'data/portfolio/{c}.json')) for c in ['portre','divat','brand','gasztro','event','video']}
def ld(lang):
    hu=lang=='hu'
    svc=[('Portréfotózás','Portrait photography'),('Lifestyle és brand fotózás','Lifestyle and brand photography'),('Gasztro- és hospitality fotózás','Food and hospitality photography'),('Rendezvényfotózás','Event photography'),('Videó és social media tartalom','Video and social media content')]
    return json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","@id":"https://dalocska.hu/#business",
     "name":"Dalocska Photography","alternateName":["Kiss Lenke Dalocska","Kiss Lenke fotós"],
     "description":"Portré, lifestyle és brand, gasztro- és hospitality fotózás, rendezvényfotózás és videós tartalomkészítés Budapesten és országosan." if hu else "Portrait, lifestyle and brand, food and hospitality photography, event photography and video content in Budapest and across Hungary.",
     "url":"https://dalocska.hu/" if hu else "https://dalocska.hu/en/","inLanguage":lang,"image":"https://dalocska.hu/img/og.jpg","email":"hello@dalocska.hu",
     "address":{"@type":"PostalAddress","addressLocality":"Budapest","addressCountry":"HU"},
     "areaServed":[{"@type":"City","name":"Budapest"},{"@type":"AdministrativeArea","name":"Pest megye"},{"@type":"Country","name":"Magyarország" if hu else "Hungary"}],
     "founder":{"@type":"Person","name":"Kiss Lenke Dalocska","jobTitle":"Fotós" if hu else "Photographer","sameAs":["https://www.instagram.com/dalocskagraphy/","https://www.facebook.com/dalocska/","https://www.tiktok.com/@dalocskagraphy"]},
     "sameAs":["https://www.instagram.com/dalocskagraphy/","https://www.facebook.com/dalocska/","https://www.tiktok.com/@dalocskagraphy"],
     "hasOfferCatalog":{"@type":"OfferCatalog","name":"Szolgáltatások" if hu else "Services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":a if hu else b,"areaServed":"Budapest"}} for a,b in svc]},
     "knowsLanguage":["hu","en"]},ensure_ascii=False)
for lang,R,path,out in [('hu','','','index.html'),('en','../','en/','en/index.html')]:
    s=tpl
    s=re.sub(r'\[\[(.*?)\|\|(.*?)\]\]',lambda m:m.group(1) if lang=='hu' else m.group(2),s,flags=re.S)
    s=s.replace('{{LANG}}',lang).replace('{{R}}',R).replace('{{PATH}}',path)
    s=s.replace('{{CUR_HU}}','aria-current="page"' if lang=='hu' else '').replace('{{CUR_EN}}','aria-current="page"' if lang=='en' else '')
    s=s.replace('{{JSONLD}}',ld(lang)).replace('{{FALLBACK}}',json.dumps(fb,ensure_ascii=False).replace('</','<\\/'))
    assert '[[' not in s and '{{' not in s, re.findall(r'(\[\[|\{\{).{0,30}',s)[:3]
    open(D+out,'w').write(s)
open(D+'sitemap.xml','w').write('''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <url><loc>https://dalocska.hu/</loc><lastmod>2026-12-02</lastmod>
    <xhtml:link rel="alternate" hreflang="hu" href="https://dalocska.hu/"/><xhtml:link rel="alternate" hreflang="en" href="https://dalocska.hu/en/"/></url>
  <url><loc>https://dalocska.hu/en/</loc><lastmod>2026-12-02</lastmod>
    <xhtml:link rel="alternate" hreflang="hu" href="https://dalocska.hu/"/><xhtml:link rel="alternate" hreflang="en" href="https://dalocska.hu/en/"/></url>
</urlset>
''')
print('built')
