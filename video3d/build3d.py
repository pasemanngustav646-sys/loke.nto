"""Baut <V>_stage.html aus engine3d.html. Aufruf: python3 build3d.py <V> [--fake]
--fake: Zeitplan aus Textlänge schätzen (zum Testen ohne Stimme)."""
import json,re,sys,os
V=sys.argv[1]; spec=json.load(open(f'{V}/spec.json'))
if '--fake' in sys.argv:
    t=0.5;sch=[]
    for l in spec['lines']:
        d=max(0.8,len(l['text'])/15.5);sch.append(dict(id=l['id'],start=round(t,3),end=round(t+d,3)));t+=d+l['gap']
    json.dump(sch,open(f'{V}/schedule.json','w'));open(f'{V}/dur.txt','w').write(str(round(sch[-1]['end']+2.3,2)))
T={x['id']:[x['start'],x['end']] for x in json.load(open(f'{V}/schedule.json'))}
D=open(f'{V}/dur.txt').read().strip()
W=json.load(open(f'{V}/words.json')) if os.path.exists(f'{V}/words.json') else {}
logo=re.search(r'<svg[^>]*>(.*)</svg>',open('logo.svg').read(),re.S).group(1).replace('#15181F','#F5F6F2').replace('#1C3D9E','#4A74F0')
h=open('engine3d.html').read()
for k,v in {'__SPEC__':json.dumps(spec,ensure_ascii=False),'__TIMES__':json.dumps(T),'__DUR__':D,'__WORDS__':json.dumps(W),'__LOGO__':logo,'__VDIR__':V}.items(): h=h.replace(k,v)
open(f'{V}_stage.html','w').write(h); print('stage ok, Dauer',D)
