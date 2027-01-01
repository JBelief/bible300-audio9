# 절마다 글자 수에 견준 길이가 이상한 곳 찾기
import os,sys,json,glob,re,numpy as np
from chs import P
X={}
for f in sorted(glob.glob('out/*/*/*.json')):
  l,v,n=f.split('/')[-3:];b,c=map(int,n[:-5].split('-'));c-=1
  T=json.load(open(f));k=0
  for i in range(10):
    B=json.load(open(os.environ['DATA']+f'/{l}-{i}.json'))
    if b<k+len(B):vs=B[b-k][c];break
    k+=len(B)
  e=T[1:]+[T[0]]
  for j,t in enumerate(vs):
    if re.search(r'\w',t or ''):X.setdefault((l,v),[]).append(((e[j+1]-e[j]-.7)/len(re.sub(r'\s','',t)),b,c+1,j+1,t))
for k,L in X.items():
  a=np.array([x[0] for x in L]);m=np.median(a);bad=[(round(x[0]/m,2),x[1:4],x[4][:40]) for x in L if not .65<x[0]/m<1.5];print(k,len(L),'절, 글자당',round(m,3),'초, 벗어남',len(bad),bad[:8])
  if any(not .35<x[0]/m<3 for x in L):sys.exit('길이가 크게 이상한 절이 있어 올리지 않습니다')
