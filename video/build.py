import json,re,sys
V=sys.argv[1]
T={x['id']:[x['start'],x['end']] for x in json.load(open(f'{V}/schedule.json'))}
D=open(f'{V}/dur.txt').read()
inner=re.search(r'<svg[^>]*>(.*)</svg>',open('logo.svg').read(),re.S).group(1)
h=open('engine.html').read().replace('__SPEC__',open(f'{V}/spec.json').read()).replace('__TIMES__',json.dumps(T)).replace('__DUR__',D).replace('__LOGO__',inner).replace('fonts/','../fonts/')
open(f'{V}/stage.html','w').write(h)
