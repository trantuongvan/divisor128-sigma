import math
import os

def main(f=math.gcd):
 a,=os.listdir('/input')
 out=open('/output/'+a[:-2]+'out','w')
 for n in map(int,[*open('/input/'+a)][1:]):
  s=1
  while n>1:
   p=n
   while 1:
    for i in range(2,min(p,38)):
     d=p-1;x=p&1
     while x==1>d&1:d>>=1;x=pow(i,d,p)
     if x not in(1,p-1):break
    else:break
    r=math.isqrt(p)
    if r*r==p:
     p=r
    else:
     c=0;g=p
     while g==p:
      c+=1;x=y=2;g=1
      while g==1:x=(x*x+c)%p;y=(y*y+c)%p;y=(y*y+c)%p;g=f(y-x,p)
     p=g
   t=1
   while n%p==0:n//=p;t=p*t+1
   s*=t
  print(s,file=out)
main()