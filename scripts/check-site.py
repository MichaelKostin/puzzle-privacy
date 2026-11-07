from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import json, xml.etree.ElementTree as ET
root=Path(__file__).resolve().parent.parent
class Page(HTMLParser):
    def __init__(self,text):
        super().__init__(); self.tags=[]; self.feed(text)
    def handle_starttag(self,tag,attrs): self.tags.append((tag,dict(attrs)))
locales=['en','es','fr','de','pt-BR','ru','be','zh-Hans','ja','ko','hi','tr','pl']
import re
for loc in locales:
    path=root/('index.html' if loc=='en' else loc+'/index.html');text=path.read_text();page=Page(text)
    assert ('html',{'lang':loc}) in page.tags
    assert sum(t=='h1' for t,a in page.tags)==1
    alts=[a for t,a in page.tags if t=='link' and a.get('rel')=='alternate']; assert len(alts)==14
    assert {a['hreflang'] for a in alts}==set(locales+['x-default'])
    canon=[a['href'] for t,a in page.tags if a.get('rel')=='canonical'];assert canon==['https://puzzle.kostin.app/'+('' if loc=='en' else loc+'/')]
    for t,a in page.tags:
        value=a.get('href',a.get('src',''))
        if value and not urlparse(value).scheme and not value.startswith('#'): assert (path.parent/urlparse(value).path).exists(),(loc,value)
    scripts=re.findall(r'<script[^>]*type="application/(?:ld\+json|json)"[^>]*>(.*?)</script>',text,re.S)
    assert len(scripts)==2
    for script in scripts: json.loads(script)
    assert '"offers"' not in text and 'aggregateRating' not in text
urls=ET.parse(root/'sitemap.xml').getroot();assert len(urls)==52
for url in urls:
    rel=url[0].text.replace('https://puzzle.kostin.app/','');path=root/rel
    assert (path/'index.html').exists() if path.is_dir() else path.exists()
assert 'Sitemap: https://puzzle.kostin.app/sitemap.xml' in (root/'robots.txt').read_text()
print('PASS: 13 locales, metadata, reciprocal alternates, JSON-LD, local assets/links and 52 sitemap URLs')

# All four page types share one script-free, page-preserving switcher.
for loc in locales:
    directory = root if loc == 'en' else root / loc
    for name in ['index.html','privacy-policy.html','terms-of-use.html','support.html']:
        path = directory / name
        text = path.read_text()
        menus = re.findall(r'<details class="language-switcher">(.*?)</details>', text, re.S)
        assert len(menus) == 1, path
        assert '<summary aria-label=' in menus[0] and '<nav aria-label=' in menus[0]
        links = [a for t,a in Page(menus[0]).tags if t == 'a']
        assert [a['lang'] for a in links] == locales, path
        assert [a['lang'] for a in links if a.get('aria-current') == 'page'] == [loc]
        for link in links:
            assert not urlparse(link['href']).scheme
            target = root if link['lang'] == 'en' else root / link['lang']
            assert (directory / link['href']).resolve() == (target / name).resolve(), (path,link)
            assert (directory / link['href']).exists()
        assert 'locale-selector' not in text and '<select' not in text
        # Ordinary links between local pages retain the current locale.
        without_menu = text.replace('<details class="language-switcher">'+menus[0]+'</details>', '')
        for tag,attrs in Page(without_menu).tags:
            href = attrs.get('href','')
            if tag == 'a' and href.endswith('.html') and not urlparse(href).scheme:
                assert (directory / href).resolve().parent == directory.resolve(), (path,href)
print('PASS: 52 shared switchers, 676 page-preserving language links and locale-consistent navigation')
