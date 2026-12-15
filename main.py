import math as m,os
def P(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 return all((x:=pow(a,d,n))<2 or x==n-1 or any(pow(x,1<<i,n)==n-1 for i in range(s)) for a in range(2,38))
def R(n):
 for c in range(1,999):
  x=2;y=c+4
  while(d:=m.gcd(x-y,n))<2:x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n
  if d<n:return d
def F(n):
 if n<2:return[]
 if(r:=m.isqrt(n))*r==n:return F(r)*2
 return[n]if P(n)else F(d:=R(n))+F(n//d)
def S(n):f=F(n);return m.prod((p**-~f.count(p)-1)//(p-1)for p in set(f))
f=os.listdir('/input')[0]
print(*map(S,map(int,open('/input/'+f).read().split()[1:])),sep='\n',file=open('/output/'+f[:-2]+'out','w'))
