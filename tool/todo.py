# make.txt 의 "첫날 끝날"에서 아직 없는 번역본만 골라 할 일 목록을 만듭니다
import json,re
a,b=map(int,re.fullmatch(r'(\d+) (\d+)\s*',open('make.txt').read()).groups());assert 187<=a<=b<=208
H=json.load(open('have.json'))['days'];T=[]
for d in range(a,b+1):
  L=[l for l in H if H[l]<d]
  if L:T.append({'day':d,'langs':','.join(L)})
print('todo='+json.dumps(T))
