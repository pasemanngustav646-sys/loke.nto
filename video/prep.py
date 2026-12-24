import json,subprocess,sys,os,shutil
V=sys.argv[1];spec=json.load(open(f'{V}/spec.json'))
for d in ('in','trim','proc'): shutil.rmtree(f'{V}/{d}',ignore_errors=True);os.makedirs(f'{V}/{d}')
for l in spec['lines']: shutil.copy(f'{V}/raw/{l["id"]}.wav',f'{V}/in/{l["id"]}.wav')
subprocess.run(['python3',os.path.join(os.path.dirname(os.path.abspath(__file__)),'trim.py'),f'{V}/in',f'{V}/trim'],capture_output=True)
t=0.6;sch=[]
for l in spec['lines']:
  f=f'{V}/trim/{l["id"]}.wav'
  subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f,'-af',('atempo=%s,'%spec.get('tempo',1) if spec.get('tempo',1)!=1 else '')+('silenceremove=stop_periods=-1:stop_duration=0.22:stop_threshold=-38dB:stop_silence=0.18,' if spec.get('tighten') else '')+'highpass=f=75,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=3:attack=8:release=120,loudnorm=I=-16:TP=-2,afade=t=in:d=0.02','-ar','48000',f'{V}/proc/{l["id"]}.wav'])
  d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'{V}/proc/{l["id"]}.wav'],capture_output=True,text=True).stdout)
  sch.append(dict(id=l['id'],start=round(t,3),end=round(t+d,3)));t+=d+l['gap']
json.dump(sch,open(f'{V}/schedule.json','w'));D=round(sch[-1]['end']+2.3,2);open(f'{V}/dur.txt','w').write(str(D));print(V,'D',D)
