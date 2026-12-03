import json,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode())
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception:return None
F="abcdefgh";D4=range(4);D0=0,1;D2=2,3
N=[F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1) for i in range(32)]
S=[-1]*128;J=[-1]*128
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
A=[0,8,0,8,0,0,0,0,3,7,7,3,6,10,10,6,10,14,14,10,15,19,19,15,21,21,21,21,0,0,0,0];Z=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);Z[q]=3*(min(f,7-f)+min(r,7-r))-6

def H(B,W,G,s,p=0):
 u=B if s==0 else W;t=W if s==0 else B;o=B|W;ms=[];sn=set()
 def jp(q,kg,oc,th,tk,pa):
  a=0
  for d in (D4 if kg else D0 if s==0 else D2):
   l=J[q*4+d]
   if l<0 or oc>>l&1:continue
   m=S[q*4+d]
   if not th>>m&1:continue
   a=1;w=tk|1<<m
   if not kg and (l>=28 if s==0 else l<4):
    k=(pa[0],l,w,1,pa+(l,) if p else 0)
    if k[:3] not in sn:sn.add(k[:3]);ms.append(k)
   else:jp(l,kg,oc&~(1<<m),th&~(1<<m),w,pa+(l,) if p else pa)
  if not a and tk:
   k=(pa[0],q,tk,0,pa if p else 0)
   if k[:3] not in sn:sn.add(k[:3]);ms.append(k)
 for q in range(32):
  if u>>q&1:jp(q,G>>q&1,o&~(1<<q),t,0,(q,))
 if ms:return ms
 for q in range(32):
  if u>>q&1:
   for d in (D4 if G>>q&1 else D0 if s==0 else D2):
    l=S[q*4+d]
    if l>=0 and not o>>l&1:ms.append((q,l,0,1 if not G>>q&1 and (l>=28 if s==0 else l<4) else 0,(q,l) if p else 0))
 return ms

def V(B,W,G,s):
 m=p=0;b=B
 while b:
  l=b&-b;q=l.bit_length()-1;b^=l
  if G&l:m+=150;p+=Z[q]
  else:m+=100;p+=A[q]
 w=W
 while w:
  l=w&-w;q=l.bit_length()-1;w^=l
  if G&l:m-=150;p-=Z[31-q]
  else:m-=100;p-=A[31-q]
 n=(B|W).bit_count()
 v=m+p+m*(24-n)//96
 return v if s==0 else -v
T={};KL=[0]*128;HI=[0]*2048;ND=[0];MV=[0];LL=[14000]
class X(Exception):pass
def R(B,W,G,s,q,d,a,b,pl,rp):
 ND[0]+=1
 if ND[0]>=LL[0]:raise X
 if q>=40:return 0
 ms=H(B,W,G,s)
 if not ms:return -10000+pl
 if rp+pl>=400:return 0
 cp=ms[0][2]!=0
 if pl>=128 or d<=0 and not cp:return V(B,W,G,s)
 ky=B|W<<32|G<<64|s<<96|q<<97
 e=T.get(ky);tm=e[3] if e else None
 if e and e[1]>=d:
  v=e[0];v=v-pl if v>9000 else v+pl if v<-9000 else v
  if e[2]==1 or e[2]==2 and v>=b or e[2]==3 and v<=a:return v
 h=s*1024;ms.sort(key=lambda m:(m==tm,m[2].bit_count(),m[3],m==KL[pl],HI[h+m[0]*32+m[1]]),reverse=True)
 a0=a;bs=-10001;bm=ms[0]
 for m in ms:
  f,t,c,k,_=m
  if s==0:B2=(B^1<<f)|1<<t;W2=W&~c
  else:W2=(W^1<<f)|1<<t;B2=B&~c
  G2=G&~c
  if G>>f&1:G2=G2^1<<f|1<<t
  elif k:G2|=1<<t
  v=-R(B2,W2,G2,1-s,0 if c else q+1,d-1,-b,-a,pl+1,rp)
  if v>bs:bs=v;bm=m
  if bs>a:a=bs
  if a>=b:
   if not c:KL[pl]=m;HI[s*1024+f*32+t]+=d*d
   break
 v=bs+pl if bs>9000 else bs-pl if bs<-9000 else bs
 T[ky]=(v,d,1 if a0<bs<b else 2 if bs>=b else 3,bm)
 if len(T)>99999:T.clear()
 return bs

def C(B,W,G,s,q,rp):
 ms=H(B,W,G,s,1)
 if len(ms)==1:return ms[0]
 SC={};bs=ms[0];ND[0]=0;MV[0]+=1;LL[0]=20000 if MV[0]<700 else 10000 if MV[0]<1200 else 5000
 for d in range(1,17):
  try:
   a=-10001;bb=-10001;bm=bs
   for m in ms:
    f,t,c,k,_=m
    if s==0:B2=(B^1<<f)|1<<t;W2=W&~c
    else:W2=(W^1<<f)|1<<t;B2=B&~c
    G2=G&~c
    if G>>f&1:G2=G2^1<<f|1<<t
    elif k:G2|=1<<t
    v=-R(B2,W2,G2,1-s,0 if c else q+1,d-1,-10001,-a,1,rp)
    SC[m]=v
    if v>bb:bb=v;bm=m
    if v>a:a=v
   bs=bm;ms.sort(key=lambda m:-SC.get(m,0))
   if bb>9000:break
  except X:break
 return bs
def Y(t):
 p=t.split();x=p[0];B=W=G=0
 for i,ch in enumerate(x):
  if ch in 'bB':B|=1<<i
  if ch in 'wW':W|=1<<i
  if ch in 'BW':G|=1<<i
 return B,W,G,0 if p[1]=='b' else 1,int(p[2])
while 1:
 g=P("/game",{})
 if not g or g.get("status")=="done":break
 while g.get("status")=="your_move":
  B,W,G,s,q=Y(g["position"]);lg=g["legal_moves"]
  if len(lg)==1:mv=lg[0]
  else:
   m=C(B,W,G,s,q,g["plies"]);mv="".join(N[x] for x in m[4])
   if mv not in lg:mv=lg[0]
  g2=P("/move",{"game":g["game"],"move":mv}) or P("/move",{"game":g["game"],"move":lg[0]})
  if not g2:break
  g=g2
