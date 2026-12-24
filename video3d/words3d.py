"""Wort-Zeitstempel (Whisper) je Satz aus <V>/proc/*.wav -> <V>/words.json  {id: [[start,end],...]} relativ zum Satzbeginn."""
import warnings;warnings.filterwarnings('ignore')
import json,sys,subprocess,numpy as np
from faster_whisper import WhisperModel
V=sys.argv[1];spec=json.load(open(f'{V}/spec.json'));m=WhisperModel('small',device='cpu',compute_type='int8');out={}
for l in spec['lines']:
  a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{V}/proc/{l["id"]}.wav','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
  seg,_=m.transcribe(a,language='de',beam_size=5,word_timestamps=True)
  out[l['id']]=[[round(w.start,3),round(w.end,3)] for s in seg for w in s.words]
  print(l['id'],len(out[l['id']]),'Wörter')
json.dump(out,open(f'{V}/words.json','w'))
