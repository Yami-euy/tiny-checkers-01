import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):
 with u.urlopen(u.Request(U+p,data=json.dumps(b).encode())) as r:return json.load(r)
S=[-1]*128;J=[-1]*128;M=[0]*32;K=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 M[q]=[0,0,2,4,7,11,16,0][r]+3*(2<=r<=5 and 2<=f<=5)-(f in(0,7))+([0,0,8,0,4,0,8,0][f] if r==0 else 0)
 K[q]=3*(min(f,7-f)+min(r,7-r))-6
 for d,(e,g) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  a=r+e;c=f+g
  if 0<=a<8 and 0<=c<8:S[q*4+d]=a*4+c//2
for q in range(128):
 t=S[q];J[q]=S[t*4+q%4] if t>=0 else -1
def gen(b,w,k,sd):
 us=b if sd==0 else w;th=w if sd==0 else b;oc=b|w;mv=[];cr=15<<28 if sd==0 else 15
 def jp(st,q,kg,oc,th,tk):
  a=0
  for d in (0,1,2,3) if kg else (0,1) if sd==0 else (2,3):
   ln=J[q*4+d]
   if ln<0 or oc>>ln&1:continue
   mid=S[q*4+d]
   if not th>>mid&1:continue
   a=1;t2=tk|1<<mid
   if not kg and cr>>ln&1:mv.append(st|ln<<5|1024|t2<<11)
   else:jp(st,ln,kg,oc&~(1<<mid),th&~(1<<mid),t2)
  if not a and tk:mv.append(st|q<<5|tk<<11)
 p=us
 while p:
  l=p&-p;p^=l;q=l.bit_length()-1;kg=k&l
  jp(q,q,kg,oc^l,th,0)
 if mv:return mv
 p=us
 while p:
  l=p&-p;p^=l;q=l.bit_length()-1;kg=k&l
  for d in (0,1,2,3) if kg else (0,1) if sd==0 else (2,3):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:mv.append(q|t<<5|(1024 if not kg and cr>>t&1 else 0))
 return mv
def ev(b,w,k,sd):
 s=0;t=0;m=b;p=(b|w).bit_count()
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1
  if k&l:s+=200+K[q];t+=200
  else:s+=100+M[q];t+=100
 m=w
 while m:
  l=m&-m;m^=l;q=l.bit_length()-1
  if k&l:s-=200+K[31-q];t-=200
  else:s-=100+M[31-q];t-=100
 s+=int(t*(24-p)/96)
 return s if sd==0 else -s
def ap(b,w,k,sd,x):
 m=x&2047;c=x>>11;f=m&31;t=m>>5&31;bf=1<<f;bt=1<<t
 if sd==0:b=b^bf|bt;w&=~c
 else:w=w^bf|bt;b&=~c
 kk=k&~c
 if k&bf:kk^=bf|bt
 elif m>>10&1:kk|=bt
 return b,w,kk,1-sd
T={};N=0;B=20000
KL=[0]*320
class A(Exception):pass
MT=100000
Z=lambda s,p:s-p if s>MT-200 else s+p if s<-MT+200 else s
def neg(b,w,k,sd,d,a,be,ply,q):
 global N
 N+=1
 if N>B:raise A
 if q>=40:return 0
 mv=gen(b,w,k,sd)
 if not mv:return -MT+ply
 cp=mv[0]>>11
 if d<=0 and not cp:return ev(b,w,k,sd)
 y=(b,w,k,sd,q);e=T.get(y);tm=-1;tc=0
 if e:
  s,ed,fl,em,ec=e
  if ed>=d:
   s=Z(s,ply)
   if fl==0 or fl==1 and s>=be or fl==2 and s<=a:return s
  tm,tc=em,ec
 L=[]
 for x in mv:
  m=x&2047;c=x>>11
  sc=1000000 if m==tm and c==tc else 100000+(c.bit_count()*4+(c&k).bit_count())*2+(m>>10&1) if c else 50000 if m>>10&1 else 40000 if x==KL[ply*2] else 30000 if x==KL[ply*2+1] else 0
  L.append((sc,x))
 L.sort(reverse=True)
 a0=a;bs=-MT-1;bx=L[0][1]
 for sc,x in L:
  nb,nw,nk,ns=ap(b,w,k,sd,x)
  s=-neg(nb,nw,nk,ns,d-1,-be,-a,ply+1,0 if x>>11 else q+1)
  if s>bs:bs=s;bx=x
  if s>a:a=s
  if a>=be:
   if not x>>11 and not x>>10&1:
    if KL[ply*2]!=x:KL[ply*2+1]=KL[ply*2];KL[ply*2]=x
   break
 fl=2 if bs<=a0 else 1 if bs>=be else 0
 ss=Z(bs,-ply)
 T[y]=(ss,d,fl,bx&2047,bx>>11)
 return bs
def rt(b,w,k,sd,q,lg):
 global N
 if len(lg)==1:return lg[0][0]
 if len(T)>400000:T.clear()
 N=0;od=[[0,t,x] for t,x in lg];bs=od[0]
 for d in range(1,65):
  try:
   a=-MT-1
   for r in od:
    nb,nw,nk,ns=ap(b,w,k,sd,r[2])
    r[0]=-neg(nb,nw,nk,ns,d-1,-MT-1,-a,1,0 if r[2]>>11 else q+1)
    if r[0]>a:a=r[0]
   od.sort(key=lambda r:-r[0]);bs=od[0]
   if bs[0]>=MT-200:break
  except A:break
 return bs[1]
def ps(p):
 s,sd,q=p.split();b=w=k=0
 for i,ch in enumerate(s):
  t=1<<i
  if ch=='b':b|=t
  elif ch=='B':b|=t;k|=t
  elif ch=='w':w|=t
  elif ch=='W':w|=t;k|=t
 return b,w,k,sd=='w',int(q)
def pm(mv,b,w,k,sd):
 s=[(int(mv[i+1])-1)*4+(ord(mv[i])-97)//2 for i in range(0,len(mv),2)];c=0
 for a,bb in zip(s,s[1:]):
  ra=a>>2;fa=(a&3)*2+(ra&1);rb=bb>>2;fb=(bb&3)*2+(rb&1)
  if abs(ra-rb)==2:c|=1<<((ra+rb)//2*4+((fa+fb)//2)//2)
 f=s[0];t=s[-1]
 cr=1 if not k>>f&1 and (t>=28 if sd==0 else t<4) else 0
 return mv,f|t<<5|cr<<10|c<<11
g=P("/game",{})
while g["status"]!="done":
 while g["status"]=="your_move":
  b,w,k,sd,q=ps(g["position"])
  lg=[pm(m,b,w,k,sd) for m in g["legal_moves"]]
  g=P("/move",{"game":g["game"],"move":rt(b,w,k,sd,q,lg)})
 g=P("/game",{})
