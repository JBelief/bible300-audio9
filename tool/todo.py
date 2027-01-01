# make.txt 의 "첫날 끝날"에서 아직 없는 번역본만 골라 할 일 목록을 만듭니다
import json,re,subprocess
from chs import chs
a,b=map(int,re.fullmatch(r'(\d+) (\d+)\s*',open('make.txt').read()).groups());assert 187<=a<=b<=208
G=set(subprocess.run(['git','ls-tree','-r','--name-only','HEAD'],capture_output=True,text=True,check=True).stdout.split());T=[]
for d in range(a,b+1):
  L=[l for l in('ko','nl','en','be','nw') if not all(f'{l}/{v}/{x}-{c+1}.json' in G for v in('F1','M2') for x,c in chs(d))]
  if L:T.append({'day':d,'langs':','.join(L)})
print('todo='+json.dumps(T))
