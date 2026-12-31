# 어느 날까지 다 있는지 세어 have.json 에 적습니다
import os,sys,json
from chs import chs
FIRST,LAST=187,208;D={}
for l in('ko','nl','en','be','nw'):
  n=FIRST-1
  while n<LAST and all(os.path.exists(f'{l}/{v}/{b}-{c+1}{e}') for v in('F1','M2') for b,c in chs(n+1) for e in('.mp3','.json')):n+=1
  D[l]=n if n>=FIRST else 0
json.dump({'days':D},open('have.json','w'),separators=(',',':'));print(D)
s=sum(os.path.getsize(os.path.join(r,f)) for l in D for r,_,F in os.walk(l) for f in F);print(round(s/1e6),'MB');assert s<980e6,'한 저장소에 담기에 너무 큽니다'
