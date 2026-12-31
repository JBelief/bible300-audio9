import json,os
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plan.json')))
def chs(d):
  s=P['starts']+[sum(P['cnt'])];out=[]
  for k in range(s[d-1],s[d]):
    b=0
    while k>=P['cnt'][b]:k-=P['cnt'][b];b+=1
    out.append((b,k))
  return out
