import json,os,sys
from urllib.request import Request as R,urlopen as U
from urllib.error import HTTPError as H
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
L=30000
LB=30000
M=10000
N=0
T={}
KL=[0]*64
HS={}
D=(1,1,-1,-1)
W=(-1,1,-1,1)
S=[[-1]*4 for _ in range(32)]
J=[[(-1,-1)]*4 for _ in range(32)]
V=[[-1]*32 for _ in range(32)]
A=[0]*32
B=[0]*32
NM=[""]*32
SQ={}
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 NM[s]=F[f]+str(r+1);SQ[NM[s]]=s
 A[s]=7*r//2+(r==0)*3
 B[s]=(6-(abs(r-3)+abs(f-3))//2)//2
 for d in range(4):
  r1,f1=r+D[d],f+W[d]
  if 0<=r1<8 and 0<=f1<8:
   t=r1*4+(f1>>1);S[s][d]=t
   r2,f2=r+2*D[d],f+2*W[d]
   if 0<=r2<8 and 0<=f2<8:
    u=r2*4+(f2>>1);J[s][d]=(t,u);V[s][u]=t
P=[0,100,150,-100,-150]
Z={".":0,"b":1,"B":2,"w":3,"W":4}
def G(b,side):
 c=[]
 for s in range(32):
  p=b[s]
  if p and (p<3)==(side>0):Dfs(b,s,side,[s],c)
 if c:return c
 m=[]
 for s in range(32):
  p=b[s]
  if p and (p<3)==(side>0):
   d=(0,1) if p==1 else (2,3) if p==3 else (0,1,2,3)
   for k in d:
    t=S[s][k]
    if t>=0 and b[t]==0:m.append((s,t))
 return m
def Dfs(b,s,side,path,out):
 p=b[s];d=(0,1) if p==1 else (2,3) if p==3 else (0,1,2,3);j=False
 for k in d:
  o,t=J[s][k]
  if t>=0 and b[t]==0 and b[o] and (b[o]<3)!=(side>0):
   j=True;z=b[o];b[s]=0;b[o]=0;b[t]=p;path.append(t)
   if p%2 and (t>27 if p<2 else t<4):out.append(tuple(path))
   else:Dfs(b,t,side,path,out)
   path.pop();b[t]=0;b[o]=z;b[s]=p
 if not j and len(path)>1:out.append(tuple(path))
def C(mv):return abs((mv[1]>>2)-(mv[0]>>2))==2
def Do2(b,mv):
 f=mv[0];q=b[f];p=q;b[f]=0;c=[]
 for i in range(1,len(mv)):
  o=V[mv[i-1]][mv[i]]
  if o>=0:c.append((o,b[o]));b[o]=0
 l=mv[-1]
 if p%2 and (l>27 if p<2 else l<4):p+=1
 b[l]=p
 return (f,q,l,c)
def Un(b,u):
 f,q,l,c=u;b[l]=0
 for o,v in c:b[o]=v
 b[f]=q
def Ev(b):
 s=0;n=0
 for q,p in enumerate(b):
  if p:
   n+=1;s+=P[p]+(1 if p<3 else -1)*(A if p&1 else B)[q if p<3 else 31-q]
 if n<=12:s+=s*(12-n)//32
 return s
def Q(b,side,a,be,pl):
 global N
 N+=1
 if N>L:return None
 st=Ev(b)*side
 if st>=be:return be
 if st>a:a=st
 m=G(b,side)
 if not m:return -(M-pl)
 if not C(m[0]):return a
 m.sort(key=lambda x:-len(x))
 for mv in m:
  u=Do2(b,mv);s=Q(b,-side,-be,-a,pl+1);Un(b,u)
  if s is None:return None
  s=-s
  if s>=be:return be
  if s>a:a=s
 return a
def Sr(b,side,dp,a,be,pl):
 global N
 N+=1
 if N>L:return None
 k=(bytes(b),side);e=T.get(k);tm=e[3] if e else None
 if e and e[0]>=dp:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 if dp<=0:return Q(b,side,a,be,pl)
 m=G(b,side)
 if not m:return -(M-pl)
 m.sort(key=lambda x:(0 if x==tm else 1,0 if x==KL[pl] else 1,-HS.get(x,0),-len(x),-((x[-1]>=28) if side>0 else (x[-1]<4))))
 bs=-10**9;bm=m[0];fl=2;al=a
 for mv in m:
  u=Do2(b,mv);s=Sr(b,-side,dp-1,-be,-al,pl+1);Un(b,u)
  if s is None:return None
  s=-s
  if s>bs:bs=s;bm=mv
  if s>al:al=s;fl=0
  if al>=be:
   fl=1
   if not C(mv):KL[pl]=mv;HS[mv]=HS.get(mv,0)+dp*dp
   break
 if len(T)>300000:T.clear()
 T[k]=(dp,bs,fl,bm)
 return bs
def Rt(b,side,lg,plies):
 global N,L
 if len(lg)==1:return lg[0]
 bs=lg[0];d=1;N=0
 L=LB>>(plies>150)
 while d<=20:
  cb=None;cs=-10**9;ab=False
  for mv in lg:
   u=Do2(b,mv);s=Sr(b,-side,d-1,-10**9,10**9 if cb is None else -cs,1);Un(b,u)
   if s is None:ab=True;break
   s=-s
   if s>cs:cs=s;cb=mv
  if ab or cb is None:break
  bs=cb;d+=1
 return bs
def Po(a,b):
 try:return json.load(U(R(E+a,data=json.dumps(b).encode(),headers={"content-type":"application/json"})))
 except H:return None
def main():
 while True:
  g=Po("/game",{})
  if not g or g.get("status")=="done":break
  while g.get("status")=="your_move":
   z=g["position"].split();b=[Z[c] for c in z[0]]
   sd=1 if z[1]=="b" else -1
   lg=[tuple(SQ[x[i:i+2]] for i in range(0,len(x),2)) for x in g["legal_moves"]]
   mv=Rt(b,sd,lg,g.get("plies",0))
   ms="".join(NM[s] for s in mv)
   g=Po("/move",{"game":g["game"],"move":ms}) or Po("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if not g:sys.exit("move refused twice")
if __name__=="__main__":main()
