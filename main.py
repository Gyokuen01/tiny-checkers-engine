import os,json,urllib.request as u
U=os.environ.get('MAKEFUN_ENV_URL','http://store:8080')
def P(p,d):
 r=u.Request(U+p,data=json.dumps(d).encode(),headers={'Content-Type':'application/json'})
 return json.load(u.urlopen(r))
N=[0];T={};R=[0]
C={'.':0,'b':1,'B':2,'w':-1,'W':-2}
JB=[[]for _ in range(32)];JW=[[]for _ in range(32)];JK=[[]for _ in range(32)]
SB=[[]for _ in range(32)];SW=[[]for _ in range(32)];SK=[[]for _ in range(32)]
PT=[[0]*32 for _ in range(5)]
for i in range(32):
 r=i//4;f=2*(i%4)+(r&1);c=4 if 2<=f<=5 and 2<=r<=5 else 0
 PT[3][i]=100+6*r+c+(8 if r==0 else 0)
 PT[4][i]=250+c+(8 if r==0 else 0)
 PT[1][i]=-100-6*(7-r)-c-(8 if r==7 else 0)
 PT[0][i]=-250-c-(8 if r==7 else 0)
 for a,d in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+d
  if 0<=x<8 and 0<=y<8:
   j=4*x+y//2;SK[i].append(j)
   if a>0:SB[i].append(j)
   else:SW[i].append(j)
   v=r+2*a;w=f+2*d
   if 0<=v<8 and 0<=w<8:
    e=(j,4*v+w//2);JK[i].append(e)
    if a>0:JB[i].append(e)
    else:JW[i].append(e)
def S(i):
 r=i//4
 return chr(97+2*(i%4)+(r&1))+str(r+1)
def J(b,i,t,o):
 p=b[i];s=1 if p>0 else-1;z=0
 for j,k in JB[i] if p==1 else JW[i] if p==-1 else JK[i]:
  if b[j]*s<0 and not b[k]:
   z=1;n=b[:];n[j]=0;n[k]=n[i];n[i]=0
   if(s>0 and k//4==7)or(s<0 and k//4==0):n[k]=2*s;o.append(t+[k])
   else:J(n,k,t+[k],o)
 if not z and len(t)>1:o.append(t)
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,[i],c)
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for j in SB[i] if p==1 else SW[i] if p==-1 else SK[i]:
    if not b[j]:m.append([i,j])
 return m
def A(b,m):
 c=b[:];p=c[m[0]];c[m[0]]=0;g=0
 for a,z in zip(m,m[1:]):
  r=a//4;f=2*(a%4)+(r&1);x=z//4;y=2*(z%4)+(x&1)
  if abs(x-r)==2:c[4*((r+x)//2)+(f+y)//4]=0;g=1
 c[m[-1]]=p;r=m[-1]//4
 if p==1 and r==7:c[m[-1]]=2
 if p==-1 and r==0:c[m[-1]]=-2
 return c,g
def E(b):
 t=0
 for i,p in enumerate(b):
  if p:t+=PT[p+2][i]
 return t
def Q(b,s,a,e,q):
 v=E(b)*s
 if v>=e:return e
 if v>a:a=v
 if q<=0:return a
 c=[]
 for i,p in enumerate(b):
  if p*s>0:J(b,i,[i],c)
 for m in c:
  n,g=A(b,m)
  v=-Q(n,-s,-e,-a,q-1)
  if v>=e:return e
  if v>a:a=v
 return a
def F(b,s,d,a,e,l,n):
 if n>=40:return 0
 N[0]+=1
 if N[0]>10000:raise StopIteration
 if d<=0:return Q(b,s,a,e,20)
 k=(tuple(b),s)
 mv=G(b,s)
 if not mv:return-100000+l
 t=T.get(k)
 if t and t in mv:mv.remove(t);mv.insert(0,t)
 w=-999999;z=0
 for j,m in enumerate(mv):
  c,g=A(b,m);h=0 if g else n+1
  v=-F(c,-s,d-1,-e,-a,l+1,h) if j==0 else -F(c,-s,d-1,-a-1,-a,l+1,h)
  if j and a<v<e:v=-F(c,-s,d-1,-e,-a,l+1,h)
  if v>w:w=v;z=m
  if l==0:R[0]=z
  if v>a:a=v
  if a>=e:break
 T[k]=z
 return w
def B(b,s,n):
 m=G(b,s)
 if len(m)<2:return m[0] if m else 0
 N[0]=0;z=m[0];d=1
 try:
  while 1:
   R[0]=z
   F(b,s,d,-999999,999999,0,n)
   z=R[0];d+=1
 except StopIteration:pass
 return z
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 n=g['game']
 while g.get('status')=='your_move':
  a=g['position'].split()
  b=[C[c] for c in a[0]];s=1 if a[1]=='b' else-1
  m=B(b,s,int(a[2]))
  v=''.join(map(S,m)) if m else 0
  cs=[v]+[x for x in g.get('legal_moves',[]) if x!=v] if v else g.get('legal_moves',[])
  for c in cs:
   try:g=P('/move',{'game':n,'move':c});break
   except Exception:pass
  else:g=P('/resign',{'game':n})
