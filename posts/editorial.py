"""Instagram-Beitrag im Lokento-Editorial-Stil (beige, Serif, Blau nur im Logo).

Aufruf:  python3 posts/editorial.py posts/beispiel.json AUSGABEORDNER
Erzeugt Lokento-Beitrag-1.png ... (1080x1350) und Lokento-Profilbild.png.

Folientypen in der JSON-Datei (slides: [...]):
  cover   {kicker, title, facts:[3 kurze Texte]}
  devices {kicker, title}                      -> Laptop + Handy mit Beispiel-Bäckerei
  grid    {kicker, title, items:[[titel, text] x4]}
  rows    {kicker, title, rows:[[titel, text, rechts-klein]]}
  pricing {kicker, title, rows:[[name, text, preis, einheit, zusatz]], foot}
  cta     {kicker, title, lead}
In title darf <i>kursiv</i> und <br> stehen.
"""
import json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = json.load(open(sys.argv[1]))
OUT = os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)
slides = spec['slides']
N = len(slides)

def head(n):
    return (f'<div class="abs" style="left:90px;right:90px;top:80px;display:flex;justify-content:space-between;align-items:center">'
            f'<svg class="logo" viewBox="29 38 479 103">__LOGO__</svg><span class="mono">{n:02d} / {N:02d}</span></div>')

def foot(l='lokento.de', r='→', bottom=76):
    return f'<div class="abs mono" style="left:90px;right:90px;bottom:{bottom}px;display:flex;justify-content:space-between"><span>{l}</span><span>{r}</span></div>'

def kick(t):
    return f'<div class="kick">{t}</div>'

DEVICES = '''
 <div class="lap" style="left:90px;top:640px;width:800px;height:500px;box-shadow:0 40px 80px rgba(21,24,31,.2)"><div class="scr"><div class="bar"><i></i><i></i><i></i><span>sonnenkorn-baeckerei.de</span></div>
  <div class="site"><div class="nav">Sonnenkorn<span>SORTIMENT · ÖFFNUNGSZEITEN · KONTAKT</span></div><div class="hero"><b>Frisch gebacken.<br>Jeden Morgen.</b><s>Heute geöffnet bis 18:00 Uhr</s><u>Jetzt anrufen</u><div class="loaf"></div></div><div class="cards"><div></div><div></div><div></div></div></div></div></div>
 <div class="base" style="left:60px;top:1140px;width:872px"></div>
 <div class="phone" style="left:720px;top:720px;width:290px;height:560px"><div class="scr">
  <div style="font:700 22px BG;color:#3B2A14">Sonnenkorn</div>
  <div style="margin-top:16px;height:200px;border-radius:14px;background:linear-gradient(120deg,#E9B44C,#C9782E);padding:20px;position:relative;overflow:hidden"><b style="font:700 26px/1.05 BG;color:#2A1A08;display:block">Frisch<br>gebacken.</b><div style="position:absolute;right:-30px;bottom:-40px;width:150px;height:150px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#F7D08A,#B8692A 60%,#7A3F14)"></div></div>
  <div style="margin-top:16px;display:grid;gap:10px">
   <div style="background:#2A1A08;color:#FBE6B8;border-radius:24px;padding:13px;text-align:center;font:600 17px IS">Anrufen</div>
   <div style="background:#EFE5D2;color:#3B2A14;border-radius:24px;padding:13px;text-align:center;font:600 17px IS">Route starten</div>
   <div style="background:#EFE5D2;color:#3B2A14;border-radius:24px;padding:13px;text-align:center;font:600 17px IS">Öffnungszeiten</div>
  </div></div></div>'''

def render(i, s):
    n = i + 1; t = s['type']; last = n == N
    r = '' if last else '→'
    if t == 'cover':
        return head(n) + f'''<div class="abs" style="left:90px;right:90px;top:300px">{kick(s['kicker'])}
 <div class="h1" style="margin-top:46px">{s['title']}</div></div>
<div class="abs" style="left:90px;right:90px;bottom:170px;border-top:2px solid #1A1A1A;padding-top:30px;display:flex;justify-content:space-between;font:500 30px IS">
 {''.join(f'<span>{f}</span>' for f in s['facts'])}</div>''' + foot(r=r)
    if t == 'devices':
        return head(n) + f'''<div class="abs" style="left:90px;right:90px;top:220px">{kick(s['kicker'])}
 <div class="h2" style="margin-top:28px">{s['title']}</div></div>''' + DEVICES + foot('Beispielentwurf', '', 40)
    if t == 'grid':
        cells = ''.join(f'<div class="cell"><div class="n">{k+1}</div><b>{a}</b><p>{b}</p></div>' for k, (a, b) in enumerate(s['items']))
        return head(n) + f'''<div class="abs" style="left:90px;right:90px;top:220px">{kick(s['kicker'])}
 <div class="h2" style="margin-top:28px;margin-bottom:60px">{s['title']}</div><div class="grid">{cells}</div></div>''' + foot(r=r)
    if t == 'rows':
        rows = ''.join(f'<div class="row"><div class="num">{k+1}</div><div style="flex:1"><b>{a}</b><p>{b}</p></div><div class="mono" style="padding-top:10px">{c}</div></div>' for k, (a, b, c) in enumerate(s['rows']))
        return head(n) + f'''<div class="abs" style="left:90px;right:90px;top:220px">{kick(s['kicker'])}
 <div class="h2" style="margin-top:28px;margin-bottom:60px">{s['title']}</div>{rows}<div style="border-top:2px solid #1A1A1A"></div></div>''' + foot(r=r)
    if t == 'pricing':
        rows = ''.join(f'<div class="row"><div style="flex:1"><b>{a}{f"<span class=tag>{e}</span>" if e else ""}</b><p>{b}</p></div><div style="text-align:right"><div class="price">{c}</div><div class="mono" style="margin-top:8px">{d}</div></div></div>' for a, b, c, d, e in s['rows'])
        return head(n) + f'''<div class="abs" style="left:90px;right:90px;top:220px">{kick(s['kicker'])}
 <div class="h2" style="margin-top:28px;margin-bottom:50px">{s['title']}</div>{rows}<div style="border-top:2px solid #1A1A1A"></div></div>''' + foot(s.get('foot', 'lokento.de'), r)
    if t == 'cta':
        return head(n) + f'''<div class="abs" style="left:90px;right:90px;top:330px">{kick(s['kicker'])}
 <div class="h1" style="margin-top:40px">{s['title']}</div>
 <div class="lead" style="margin-top:50px;max-width:800px">{s['lead']}</div></div>
<div class="abs" style="left:90px;bottom:170px;display:flex;align-items:center;gap:26px"><span style="background:#1A1A1A;color:#EAE3D6;font:600 34px IS;padding:24px 44px;border-radius:999px">Link in der Bio</span><span style="font:500 32px IS">lokento.de</span></div>''' + foot('lokento.de', '')
    raise SystemExit('Unbekannter Folientyp: ' + t)

FONTS = '''@font-face{font-family:"BG";font-weight:700;src:url(fonts/bricolage-grotesque-latin-700-normal.woff2)}
@font-face{font-family:"IS";font-weight:400;src:url(fonts/instrument-sans-latin-400-normal.woff2)}
@font-face{font-family:"IS";font-weight:500;src:url(fonts/instrument-sans-latin-500-normal.woff2)}
@font-face{font-family:"IS";font-weight:600;src:url(fonts/instrument-sans-latin-600-normal.woff2)}
@font-face{font-family:"SE";font-style:normal;src:url(fonts/instrument-serif-latin-400-normal.woff2)}
@font-face{font-family:"SE";font-style:italic;src:url(fonts/instrument-serif-latin-400-italic.woff2)}
@font-face{font-family:"JM";font-weight:500;src:url(fonts/jetbrains-mono-latin-500-normal.woff2)}
'''
CSS = FONTS + '''*{margin:0;padding:0;box-sizing:border-box}body{background:#777}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;background:#EAE3D6;color:#1A1A1A;font-family:IS;margin-bottom:20px}
.abs{position:absolute}.logo{width:210px;display:block}.mono{font:500 24px JM;letter-spacing:1px;color:#6E675C}
.kick{font:600 26px IS;letter-spacing:4px;text-transform:uppercase;color:#6E675C}
.h1{font:400 150px/0.95 SE;letter-spacing:-3px}.h2{font:400 100px/1 SE;letter-spacing:-2px}
.lead{font:400 38px/1.4 IS;color:#4A453D}
.grid{display:grid;grid-template-columns:1fr 1fr}
.cell{padding:38px 40px 40px 0;border-top:2px solid #1A1A1A}.cell:nth-child(even){padding-left:44px;border-left:1px solid #BFB6A6}
.cell .n{font:italic 400 64px/1 SE}.cell b{display:block;font:600 40px/1.15 IS;margin:16px 0 12px}.cell p{font:400 29px/1.4 IS;color:#4A453D}
.row{display:flex;gap:40px;padding:36px 0;border-top:2px solid #1A1A1A}
.num{font:italic 400 84px/0.9 SE;width:70px;flex:none}.row b{display:block;font:600 42px/1.15 IS}.row p{font:400 30px/1.4 IS;color:#4A453D;margin-top:8px}
.price{font:400 84px/1 SE;letter-spacing:-1px}
.tag{display:inline-block;font:italic 400 30px SE;color:#6E675C;margin-left:16px}
.lap{position:absolute;border-radius:22px 22px 0 0;background:#1A1A1A;padding:18px 18px 0}
.lap .scr{background:#FBF7EE;border-radius:8px 8px 0 0;overflow:hidden;height:100%}
.base{position:absolute;height:26px;border-radius:0 0 26px 26px;background:linear-gradient(#C9CCD2,#9EA2AA)}
.bar{height:44px;background:#E9E6DE;display:flex;align-items:center;padding:0 18px;gap:10px}
.bar i{width:14px;height:14px;border-radius:50%;background:#C9C3B5;display:block}
.bar span{margin-left:20px;flex:1;height:26px;border-radius:13px;background:#F8F5EE;font:500 16px IS;color:#8A8578;display:flex;align-items:center;padding-left:16px}
.site{padding:26px 34px;font-family:IS}
.site .nav{display:flex;justify-content:space-between;font:700 24px BG;color:#3B2A14}.site .nav span{font:500 17px IS;color:#7A6A52;letter-spacing:1px}
.hero{margin-top:22px;height:270px;border-radius:14px;background:linear-gradient(120deg,#E9B44C,#C9782E);position:relative;overflow:hidden;padding:34px}
.hero b{font:700 46px/1.02 BG;color:#2A1A08;display:block;letter-spacing:-1px}.hero s{text-decoration:none;display:block;font:500 19px IS;color:#3B240A;margin-top:12px}
.hero u{text-decoration:none;position:absolute;left:34px;bottom:30px;background:#2A1A08;color:#FBE6B8;border-radius:30px;padding:10px 22px;font:600 17px IS}
.loaf{position:absolute;right:-40px;bottom:-60px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 40% 35%,#F7D08A,#B8692A 60%,#7A3F14)}
.cards{display:flex;gap:16px;margin-top:18px}.cards div{flex:1;height:90px;border-radius:10px;background:#EFE5D2}
.phone{position:absolute;border-radius:46px;background:#1A1A1A;padding:14px;box-shadow:0 40px 80px rgba(21,24,31,.25)}
.phone .scr{background:#FBF7EE;border-radius:34px;overflow:hidden;height:100%;padding:44px 20px 0}
'''

body = ''.join(f'<div class="s" id="s{i+1}">{render(i, s)}</div>' for i, s in enumerate(slides))
pp = '''<div id="pp" style="width:1080px;height:1080px;background:#EAE3D6;display:flex;align-items:center;justify-content:center">
<svg width="520" height="520" viewBox="86 48 82 98"><path d="M126.274,141.08 L99.63,109.53 A34.874,34.874 0 1 1 152.92,109.53 Z" fill="#1C3D9E"/><circle cx="126.274" cy="87.03" r="13.95" fill="#F4C430"/></svg></div>'''
logo = re.sub(r'^<svg[^>]*>|</svg>\s*$', '', open(os.path.join(HERE, 'logo.svg')).read().strip()).replace('#15181F', '#1A1A1A')
html = f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{body}{pp}</body></html>'.replace('__LOGO__', logo)
page = os.path.join(HERE, '_build.html')
open(page, 'w').write(html)

js = f'''const {{chromium}}=require('playwright');
(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1080,height:1400}}}});
await p.goto('file://{page}');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
for(let i=1;i<={N};i++)await p.locator('#s'+i).screenshot({{path:'{OUT}/Lokento-Beitrag-'+i+'.png'}});
await p.locator('#pp').screenshot({{path:'{OUT}/Lokento-Profilbild.png'}});await b.close();}})();'''
subprocess.run(['node', '-e', js], check=True)
print('FERTIG', OUT, N, 'Folien')
