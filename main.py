import os,json,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL','')
RC=[(i//4,2*(i%4)+(i//4&1)) for i in range(32)]
G=[[-1]*8 for _ in range(8)]
for i,(r,c) in enumerate(RC):G[r][c]=i
NB=[]
for i,(r,c) in enumerate(RC):
 q=[]
 for dr,dc in ((-1,-1),(-1,1),(1,-1),(1,1)):
  m=G[r+dr][c+dc] if 0<=r+dr<8 and 0<=c+dc<8 else -1
  l=G[r+2*dr][c+2*dc] if 0<=r+2*dr<8 and 0<=c+2*dc<8 else -1
  q.append((dr,m,l))
 NB.append(tuple(q))
PM=tuple((i//4)*7 for i in range(32))
PK=tuple(8 if 2<=r<=5 and 2<=c<=5 else 2 for r,c in RC)
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
TT={};N=0;T=0;D=0;BUD=16000
class AB(Exception):pass
def parse(p):
 s,t,_=p.split(' ')
 return [M[c] for c in s],1 if t=='b' else -1
def sq(i):
 r,c=RC[i]
 return chr(97+c)+str(r+1)
def movestr(m):return ''.join(sq(i) for i in m[0])
def jumps(b,t,s,p,tk,out):
 f=0;q=b[s]
 for d,m,l in NB[s]:
  if m>=0 and l>=0 and b[l]==0 and b[m]*t<0 and (abs(q)==2 or d*t>0):
   f=1;v=b[m];b[l]=q;b[s]=0;b[m]=0
   if abs(q)==1 and l//4==(7 if t>0 else 0):out.append((p+(l,),tk+((m,v),)))
   else:jumps(b,t,l,p+(l,),tk+((m,v),),out)
   b[s]=q;b[m]=v;b[l]=0
 if not f and len(p)>1:out.append((p,tk))
def gen(b,t):
 o=[]
 for s in range(32):
  if b[s]*t>0:jumps(b,t,s,(s,),(),o)
 if o:return o
 for s in range(32):
  q=b[s]
  if q*t>0:
   for d,m,l in NB[s]:
    if m>=0 and b[m]==0 and (abs(q)==2 or d*t>0):o.append(((s,m),()))
 return o
def apply(b,m,t):
 p,cp=m;q=b[p[0]]
 b[p[0]]=0
 for c,_ in cp:b[c]=0
 b[p[-1]]=2*t if abs(q)==1 and p[-1]//4==(7 if t>0 else 0) else q
 return q
def undo(b,m,t,q):
 p,cp=m
 b[p[-1]]=0;b[p[0]]=q
 for c,v in cp:b[c]=v
def ev(b,t):
 s=0;n=0
 for i,q in enumerate(b):
  if q:
   n+=1
   if q==1:s+=100+PM[i]
   elif q==2:s+=200+PK[i]
   elif q==-1:s-=100+PM[31-i]
   else:s-=200+PK[31-i]
 if n<13:s=s*(100+(12-n)*6)//100
 return s*t
def qs(b,t,a,be,pl):
 global N
 N+=1
 if N>BUD:raise AB
 s=ev(b,t)
 if s>=be:return be
 if s>a:a=s
 ms=gen(b,t)
 if not ms:return -9999+pl
 cp=[m for m in ms if m[1]]
 if not cp:return a
 cp.sort(key=lambda m:-sum(abs(b[c]) for c,_ in m[1]))
 for m in cp:
  q=apply(b,m,t)
  v=-qs(b,-t,-be,-a,pl+1)
  undo(b,m,t,q)
  if v>a:a=v
  if a>=be:return be
 return a
def search(b,t,d,a,be,pl):
 global N
 N+=1
 if N>BUD:raise AB
 if d<=0:return qs(b,t,a,be,pl)
 k=(tuple(b),t);e=TT.get(k);ao=a
 if e and e[1]>=d:
  v,_,f,mv=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 ms=gen(b,t)
 if not ms:return -9999+pl
 ms.sort(key=lambda m:-sum(abs(b[c]) for c,_ in m[1]))
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 best=-10**9;bm=ms[0]
 for m in ms:
  q=apply(b,m,t)
  v=-search(b,-t,d-1,-be,-a,pl+1)
  undo(b,m,t,q)
  if v>best:best=v;bm=m
  if best>a:a=best
  if a>=be:break
 TT[k]=(best,d,0 if ao<best<be else 1 if best>=be else 2,bm)
 return best
def choose(b,t):
 global N,T,D,BUD
 ms=gen(b,t)
 if len(ms)<2:return ms[0]
 if len(TT)>250000:TT.clear()
 BUD=16000 if T<2500000 else 12000 if T<4000000 else 8000 if T<5500000 else 5000 if T<7000000 else 3000
 best=ms[0];D=0;d=1
 while d<=24:
  N=0
  try:
   ms.remove(best);ms.insert(0,best)
   nb=ms[0];al=-10**9
   for m in ms:
    q=apply(b,m,t)
    v=-search(b,-t,d-1,-10**9,-al,1)
    undo(b,m,t,q)
    if v>al:al=v;nb=m
   best=nb;D=d;T+=N;d+=1
  except AB:
   T+=N;break
 return best
def req(o,p):
 r=urllib.request.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(r) as x:return json.load(x)
if __name__=='__main__':
 while 1:
  s=req({},'/game')
  if s.get('status')=='done':break
  g=s['game']
  while s.get('status')=='your_move':
   b,t=parse(s['position'])
   try:s=req({'game':g,'move':movestr(choose(b,t))},'/move')
   except Exception:
    lm=s.get('legal_moves')
    if not lm:break
    try:s=req({'game':g,'move':lm[0]},'/move')
    except Exception:break
