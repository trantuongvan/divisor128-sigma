import math
import os

def main():
 d, = os.listdir('/input')
 a = open('/output/'+d[:-2]+'out','w')
 for s in list(map(int, open('/input/'+d)))[1:]:
  n = 1
  while s>1:
   t=s
   while 1:
    for o in range(2,min(38,t)):
     r=t-1;i=t&1
     while i==1>r&1:r>>=1;i=pow(o,r,t)
     if t-1>i!=1:break
    else:break
    d=0;i=math.isqrt(t)
    if i*i-t:i=t
    while i==t:
     d+=1;o=r=0;i=1
     while i==1:r=(r*r+d)%t;o=(o*o+d)%t;o=(o*o+d)%t;i=math.gcd(o-r,t)
    t=i
   r=n
   while not s%t:s//=t;n=t*n+r
  print(n, file=a)
main()