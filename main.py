import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
N={}
for i in range(32):
 r=i//4;c=i%4*2+r%2
 for d in((1,1),(1,-1),(-1,1),(-1,-1)):
  a=r+d[0];e=c+d[1]
  N[i,d]=a*4+(e-a%2)//2 if 0<=a<8 and 0<=e<8 and(a+e)%2==0 else-1
D=((1,1),(1,-1),(-1,1),(-1,-1))
Y="00001110022112200221122001110000"
def J(b,i,p,s,P,C,O):
 f=0
 for d in D if abs(p)==2 else((s,1),(s,-1)):
  j=N[i,d];k=N[j,d]if j>=0 else-1
  if j>=0 and k>=0 and b[j]*s<0 and b[k]==0:
   q=b[j];b[j]=0;b[i]=0;b[k]=p
   if abs(p)==1 and(k//4==7 if s>0 else k//4==0):O.append((tuple(P+[k]),tuple(C+[(j,q)])))
   else:J(b,k,p,s,P+[k],C+[(j,q)],O)
   b[j]=q;b[i]=p;b[k]=0;f=1
 if not f and len(P)>1:O.append((tuple(P),tuple(C)))
def G(b,s):
 O=[];Q=[]
 for i,p in enumerate(b):
  if p*s>0:
   J(b,i,p,s,[i],[],O)
   if not O:
    for d in D if abs(p)==2 else((s,1),(s,-1)):
     j=N[i,d]
     if j>=0 and b[j]==0:Q.append(((i,j),()))
 return O or Q
def V(b,s):
 v=0;n=0
 for i,p in enumerate(b):
  if p:
   n+=1;v+=(100 if abs(p)==1 else 200)*(1 if p>0 else-1)
   if abs(p)==1:v+=(i//4 if p>0 else i//4-7)*6
   if abs(p)==2:v+=(int(Y[i])*4)*(1 if p>0 else-1)
 return v*s*5//4 if n<=8 else v*s
T={};C=[0]
def A(b,s,d,a,e):
 C[0]+=1
 if C[0]>24000:raise Exception
 k=(tuple(b),s)
 z=None;mm=None
 if k in T:
  z,dd,f,mm=T[k]
  if dd>=d:
   if f==0:return z
   if f==1 and z>=e:return z
   if f==-1 and z<=a:return z
 if d<=0:
  v=V(b,s)
  if v>=e:return v
  a=max(a,v);w=v;m=[x for x in G(b,s)if x[1]]
  if not m:return v
 else:
  m=G(b,s)
  if not m:return-99999
  v=-99999;w=m[0]
  if len(m)>1:m.sort(key=lambda x:(x[0]!=mm,-sum(abs(q)for j,q in x[1]),-(x[0][-1]//4==7 if s>0 else x[0][-1]//4==0)))
  o=a
  for x in m:
   P=x[0];p=b[P[0]];b[P[0]]=0
   for j,q in x[1]:b[j]=0
   b[P[-1]]=2*s if abs(p)==1 and(P[-1]//4==7 if s>0 else P[-1]//4==0)else p
   r=-A(b,-s,d-1,-e,-a)
   b[P[-1]]=0
   for j,q in x[1]:b[j]=q
   b[P[0]]=p
   if r>v:v=r;w=x
   if v>a:a=v
   if a>=e:break
  T[k]=(v,d,1 if v>=e else-1 if v<=o else 0,w)
  return v
 v=w
 if len(m)>1:m.sort(key=lambda x:(x[0]!=mm,-sum(abs(q)for j,q in x[1]),-(x[0][-1]//4==7 if s>0 else x[0][-1]//4==0)))
 for x in m:
  if w+100*sum(abs(q)for j,q in x[1])+150<a:continue
  P=x[0];p=b[P[0]];b[P[0]]=0
  for j,q in x[1]:b[j]=0
  b[P[-1]]=2*s if abs(p)==1 and(P[-1]//4==7 if s>0 else P[-1]//4==0)else p
  r=-A(b,-s,0,-e,-a)
  b[P[-1]]=0
  for j,q in x[1]:b[j]=q
  b[P[0]]=p
  if r>v:v=r
  if v>a:a=v
  if a>=e:break
 return v
def R(b,s):
 m=G(b,s)
 if len(m)<2:return m[0]
 z=m[0];n=sum(1 for p in b if p)
 for d in range(1,9 if n>10 else 14):
  C[0]=0
  try:
   w=[];a=-10**9
   for x in m:
    P=x[0];p=b[P[0]];b[P[0]]=0
    for j,q in x[1]:b[j]=0
    b[P[-1]]=2*s if abs(p)==1 and(P[-1]//4==7 if s>0 else P[-1]//4==0)else p
    r=-A(b,-s,d-1,-10**9,-a)
    b[P[-1]]=0
    for j,q in x[1]:b[j]=q
    b[P[0]]=p
    w.append((r,x))
    if r>a:a=r
   w.sort(key=lambda t:-t[0]);m=[x for r,x in w];z=m[0]
  except Exception:break
 return z
def P(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with u.urlopen(q)as r:return json.load(r)
M={"b":1,"B":2,"w":-1,"W":-2,".":0}
def F(t):
 r=t//4;c=t%4*2+r%2
 return "abcdefgh"[c]+str(r+1)
while 1:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  s=1 if g["position"].split()[1]=="b" else-1
  b=[M[x]for x in g["position"].split()[0]]
  x=R(b,s)
  g=P("/move",{"game":g["game"],"move":"".join(F(t)for t in x[0])})
