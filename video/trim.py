import warnings;warnings.filterwarnings('ignore')
import subprocess,sys,os,numpy as np
from faster_whisper import WhisperModel
SRC,OUT=sys.argv[1],sys.argv[2]
M=WhisperModel("small",device="cpu",compute_type="int8")
for f in sorted(os.listdir(SRC)):
    if not f.endswith('.wav') or '_raw' in f: continue
    a=np.frombuffer(subprocess.run(['ffmpeg','-loglevel','error','-i',f'{SRC}/{f}','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    segs,_=M.transcribe(a,language="de",beam_size=5,word_timestamps=True)
    ws=[w for s in segs for w in s.words]
    st=max(0,ws[0].start-0.12); en=min(len(a)/16000,ws[-1].end+0.28)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'{SRC}/{f}','-af',f'atrim={st}:{en},asetpts=N/SR/TB,silenceremove=stop_periods=-1:stop_duration=0.3:stop_threshold=-42dB:stop_silence=0.22','-ar','24000',f'{OUT}/{f}'],check=True)
    print(f, round(len(a)/16000,2),'->',round(en-st,2), ''.join(w.word for w in ws)[-40:])
