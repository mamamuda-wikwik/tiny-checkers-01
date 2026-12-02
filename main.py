import os,json,urllib.request as u
M=10000;I=10**9
PM=(-1,8,4,8,0,0,0,-1,1,5,5,5,4,7,7,3,6,10,10,10,11,14,14,10,15,16,16,16,0,0,0,0)
SN=[];JN=[];SQ=[];PK=[]
for s in range(32):
 r,p=s>>2,s&3;f=p*2+(r&1);SQ.append(chr(97+f)+str(r+1));PK.append(4*min(r,7-r,f,7-f));a=[];b=[]
 for d,e in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+d,f+e;a.append(x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1)
  x,y=r+2*d,f+2*e;b.append(x*4+(y-(x&1))//2 if 0<=x<8 and 0<=y<8 else -1)
 SN.append(tuple(a));JN.append(tuple(b))
T={};H={};N=[0];B=20000
class A(Exception):pass
def J(b,i,p,s,d,e,pa,ca,o):
 f=0;mn=1 if s==0 else 3
 for x in d:
  m=SN[i][x];t=JN[i][x]
  if m>=0 and t>=0 and b[m] in e and not b[t]:
   f=1
   if p==mn and(t>=28 if s==0 else t<4):o.append((pa+(t,),ca+(m,)))
   else:
    v=b[m];b[m]=0;b[i]=0;b[t]=p
    if not J(b,t,p,s,d,e,pa+(t,),ca+(m,),o):o.append((pa+(t,),ca+(m,)))
    b[i]=p;b[t]=0;b[m]=v
 return f
def G(b,s):
 mn=1 if s==0 else 3;e=(3,4)if s==0 else(1,2);c=[];v=[]
 for i in range(32):
  p=b[i]
  if p==mn or p==mn+1:
   d=(0,1)if p==mn and s==0 else(2,3)if p==mn else(0,1,2,3)
   J(b,i,p,s,d,e,(i,),(),c)
   for x in d:
    t=SN[i][x]
    if t>=0 and not b[t]:v.append(((i,t),()))
 return c or v
def Y(b,m):
 p,q=m;c=b[:];z=c[p[0]];c[p[0]]=0
 for x in q:c[x]=0
 t=p[-1]
 if z==1 and t>=28:z=2
 elif z==3 and t<4:z=4
 c[t]=z;return c
def E(b,s):
 v=0;m=0;n=0
 for i,p in enumerate(b):
  if p==1:v+=100+PM[i];m+=100;n+=1
  elif p==2:v+=175+PK[i];m+=175;n+=1
  elif p==3:v-=100+PM[31-i];m-=100;n+=1
  elif p==4:v-=175+PK[31-i];m-=175;n+=1
 v+=m*(24-n)//96
 return v+4 if s==0 else -v+4
def O(v,b,s,t):
 def k(m):
  a,c=m;w=H.get((s,a[0],a[-1]),0)
  if t and m==t:w+=1000000
  if c:
   w+=10000
   for x in c:w+=175 if b[x] in(2,4)else 100
  p=b[a[0]]
  if(p==1 and a[-1]>=28)or(p==3 and a[-1]<4):w+=5000
  return -w
 v.sort(key=k);return v
def W(b,s,a,e,l,v):
 N[0]+=1
 if(N[0]&1023)==0 and N[0]>B:raise A
 z=-I;c=a
 for m in sorted(v,key=lambda m:-sum(175 if b[x] in(2,4)else 100 for x in m[1])):
  d=Y(b,m);g=G(d,1-s)
  if not g:q=M-l-1
  elif not g[0][1]:q=-E(d,1-s)
  else:q=-W(d,1-s,-e,-c,l+1,g)
  if q>z:z=q
  if q>c:c=q
  if c>=e:break
 return z
def S(b,s,d,a,e,l,n):
 N[0]+=1
 if(N[0]&1023)==0 and N[0]>B:raise A
 if n>=40:return 0
 y=(bytes(b),s,n);g=T.get(y);t=None
 if g and g[0]>=d:
  if g[1]==0:return g[2]
  if g[1]==1 and g[2]>=e:return g[2]
  if g[1]==2 and g[2]<=a:return g[2]
  t=g[3]
 v=G(b,s)
 if not v:return -M+l
 if d<=0:
  if not v[0][1]:return E(b,s)
  return W(b,s,a,e,l,v)
 O(v,b,s,t)
 z=-I;w=None;c=a;o=a
 for m in v:
  q=-S(Y(b,m),1-s,d-1,-e,-c,l+1,0 if m[1]else n+1)
  if q>z:z=q;w=m
  if q>c:c=q
  if c>=e:
   if not m[1]:
    j=(s,m[0][0],m[0][-1]);H[j]=H.get(j,0)+d*d
   break
 f=1 if z>=e else(2 if z<=o else 0)
 if abs(z)<9000 and len(T)<300000:T[y]=(d,f,z,w)
 return z
def R(b,s,d,v,n):
 O(v,b,s,None);w=None;z=-I;c=-I
 for m in v:
  q=-S(Y(b,m),1-s,d-1,-I,-c,1,0 if m[1]else n+1)
  if q>z:z=q;w=m
  if q>c:c=q
 return z,w
def C(b,s,n):
 v=G(b,s)
 if len(v)==1:return ''.join(SQ[x]for x in v[0][0])
 N[0]=0;w=v[0]
 for d in range(2,13):
  try:q,w=R(b,s,d,v,n)
  except A:break
  if N[0]>B:break
 return ''.join(SQ[x]for x in w[0])
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:8080')
def P(p,o):
 for _ in(0,1):
  try:
   q=u.Request(U+p,data=json.dumps(o).encode(),headers={'Content-Type':'application/json'});return json.loads(u.urlopen(q).read())
  except Exception:pass
 raise Exception()
def V(g):
 p,s,n=g['position'].split();mp={'.':0,'b':1,'B':2,'w':3,'W':4};b=[mp[c]for c in p];s=0 if s=='b'else 1;n=int(n)
 L=g.get('legal_moves')or[]
 if not L:return None
 m=C(b,s,n)
 for c in(m,L[0]):
  try:r=P('/move',{'game':g['game'],'move':c})
  except Exception:return None
  if r.get('status')in('your_move','over'):return r
 try:P('/resign',{'game':g['game']})
 except Exception:pass
 return None
def main():
 while 1:
  try:g=P('/game',{})
  except Exception:return
  if g.get('status')=='done':return
  while g.get('status')=='your_move':
   g2=V(g)
   if g2 is None:break
   g=g2
if __name__=='__main__':main()
