import warnings;warnings.filterwarnings('ignore')
import json,sys,subprocess,urllib.request,difflib,re,shutil,numpy as np
from faster_whisper import WhisperModel
m=WhisperModel('small',device='cpu',compute_type='int8')
V=sys.argv[1]; spec=json.load(open(f'{V}/spec.json')); L=spec['lines']
import os;VID={'spr':'pqHfZKP75CvOlQylNhV4','kun':'EXAVITQu4vr4xnSDxMaL'}; os.makedirs(f'{V}/raw',exist_ok=True)
NUM={'zwölfhundertneunzig':'1290','sechshundertneunzig':'690','neunundsechzig':'69','zwanzig':'20','vierzehn':'14','drei':'3','sechs':'6','eins':'1','zwei':'2'}
def norm(s):
  s=s.lower()
  for k,v in NUM.items(): s=s.replace(k,v)
  return re.sub(r'[^a-zäöüß0-9 ]','',re.sub(r'[-–]',' ',s)).replace(' ','')
def asr(fn):
  a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',fn,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
  s,_=m.transcribe(a,language='de',beam_size=5);return ''.join(x.text for x in s).strip()
for k,l in enumerate(L):
  out=f'{V}/raw/{l["id"]}.wav'
  if 'reuse' in l: shutil.copy(l['reuse'],out);continue
  if os.path.exists(out): print('SKIP',l['id'],'(schon vorhanden)');continue
  best=None
  for seed in (5,9,13):
    b=dict(text=l['text'],model_id='eleven_turbo_v2_5',language_code='de',seed=seed,voice_settings=dict(stability=0.42,similarity_boost=0.8,style=0.35,use_speaker_boost=True,speed=1.06))
    vv=l.get('voice','spr');pv=' '.join(x['text'] for x in L[max(0,k-2):k] if x.get('voice','spr')==vv); nx=L[k+1]['text'] if k+1<len(L) and L[k+1].get('voice','spr')==vv else None
    if pv:b['previous_text']=pv
    if nx:b['next_text']=nx
    r=urllib.request.Request(('https://api.elevenlabs.io/v1/text-to-speech/'+VID[l.get('voice','spr')]+'?output_format=mp3_44100_128'),data=json.dumps(b).encode(),headers={'Content-Type':'application/json','xi-api-key':'proxy-injected'})
    mp=f'{V}/raw/{l["id"]}_{seed}.mp3';open(mp,'wb').write(urllib.request.urlopen(r).read())
    t=asr(mp);sc=difflib.SequenceMatcher(None,norm(t),norm(l['text'])).ratio()
    print(V,l['id'],seed,round(sc,2),t,flush=True)
    if best is None or sc>best[0]: best=(sc,mp)
    if sc>=0.95: break
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',best[1],'-ar','24000','-ac','1',out])
  print('PICK',l['id'],best,flush=True)
