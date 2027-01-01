# 하루치 소리 파일(mp3)과 절 시작 시각(json)을 만듭니다: python make.py 날 번역본,번역본
# 본문은 앱 저장소(bible300)의 data 폴더에서 읽습니다. 같은 명령을 여러 개 띄우면 장을 나눠서 만듭니다.
import sys,os,json,re,subprocess,time,numpy as np
from num2words import num2words
from supertonic import TTS
from chs import P,chs
tts=TTS(model_dir=os.environ['MODEL'],auto_download=False);SR=tts.sample_rate;ST={}
def text(l,b,c):
  k=0
  for i in range(10):
    B=json.load(open(f"{os.environ['DATA']}/{l}-{i}.json"))
    if b<k+len(B):return B[b-k][c]
    k+=len(B)
O='out'
S='영일이삼사오육칠팔구'
def ko(n):return ''.join(x for x in[(S[n//100] if n>199 else '')+'백' if n>99 else '',(S[n//10%10] if n//10%10>1 else '')+'십' if n//10%10 else '',S[n%10] if n%10 else ''])
NW=lambda s,**k:num2words(int(s.replace('.','')),lang='nl',**k)
def nums(v): # 130 -> honderddertig, 1.500 -> duizend vijfhonderd, 601e, 1,1
  v=re.sub(r'\b(\d+(?:\.\d{3})*)(?:ste|de|e)\b',lambda m:NW(m[1],to='ordinal'),v)
  v=re.sub(r'\b(\d+),(\d+)\b',lambda m:NW(m[1])+' komma '+NW(m[2]),v)
  return re.sub(r'\b\d+(?:\.\d{3})*\b',lambda m:NW(m[0]),v)
def clean(v,l):
  if l=='nw':v=nums(v)
  if l=='be':v=re.sub(r"\b[A-Z]{2,}\b",lambda m:m[0].capitalize(),v)
  l={'be':'en','nw':'nl'}.get(l,l)
  v=v.replace('HEERE','Heere').replace('HEER','Heer') if l=='nl' else v.replace('LORD','Lord').replace('GOD','God') if l=='en' else v
  v=re.sub(r'[\[\]「」()*+\u0590-\u05ff]',' ',v).replace('―',', ').replace('—',', ').replace('…','. ')
  v=re.sub(r'\s+([,.;:!?])',r'\1',re.sub(r'\s+',' ',v)).strip()
  if not re.search(r'\w',v):return '' # 원문에 비어 있는 절
  if l=='ko' and v and v[-1] not in '.?!':v+='.'
  return v
def say(v,l,vo):
  s=ST.setdefault(vo,tts.get_voice_style(voice_name=vo));w,_=tts.synthesize(v,voice_style=s,lang={'be':'en','nw':'nl'}.get(l,l),speed=.98,total_steps=8,silence_duration=.25);return np.squeeze(w).astype(np.float32)
def title(l,b,c):
  l={'be':'en','nw':'nl'}.get(l,l)
  if l=='ko':return P['ko'][b]+(f" {ko(c+1)} {'편' if b==18 else '장'}" if P['cnt'][b]>1 else '')+'.'
  if l=='en':
    n=P['en'][b].replace('III ','3 ').replace('II ','2 ').replace('I ','1 ');n='Revelation' if 'Revelation' in n else re.sub(r'^1 ','First ',re.sub(r'^2 ','Second ',re.sub(r'^3 ','Third ',n)));return n+(f' {c+1}' if P['cnt'][b]>1 else '')+'.'
  n=re.sub(r'^1 ','Eerste ',re.sub(r'^2 ','Tweede ',re.sub(r'^3 ','Derde ',P['nl'][b])))
  return n+(f' {c+1}' if P['cnt'][b]>1 else '')+'.'
def one(l,vo,b,c):
  f=f'{O}/{l}/{vo}/{b}-{c+1}';os.makedirs(os.path.dirname(f),exist_ok=True)
  if os.path.exists(f+'.json'):return
  try:os.close(os.open(f+'.lock',os.O_CREAT|os.O_EXCL))
  except FileExistsError:return
  t0=time.time();w=[say(title(l,b,c),l,vo),np.zeros(int(SR*.8),np.float32)];n=sum(map(len,w));T=[]
  for v in text(l,b,c):
    T.append(round(n/SR,1));v=clean(v or '',l)
    if v:x=[say(v,l,vo),np.zeros(int(SR*.45),np.float32)];w+=x;n+=sum(map(len,x))
  a=np.concatenate(w);assert np.isfinite(a).all()
  subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-18:TP=-2','-ar','24000','-b:a','32k','-write_xing','1',f+'.mp3'],input=a.tobytes(),check=True)
  json.dump([round(n/SR,1)]+T,open(f+'.json','w'),separators=(',',':'));os.remove(f+'.lock');print(l,vo,b,c+1,round(n/SR),'초',round(n/SR/(time.time()-t0),1),'배속',flush=True)
if __name__=='__main__':
  for l in sys.argv[2].split(','):
    for vo in('F1','M2'):
      for b,c in chs(int(sys.argv[1])):one(l,vo,b,c)
