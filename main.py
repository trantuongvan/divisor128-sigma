import math
import os
t,=os.listdir('/input')
a = open('/output/'+t[:-2]+'out','w')
for s in list(map(int, open('/input/'+t)))[1:]:
  n=1
  r=s
  while r>1:
    for i in range(2,min(38,r)):
      t=r-1;o=pow(i,t,r)
      while o==1>t&1:t>>=1;o=pow(i,t,r)
      if r-1>o!=1:
        v=0;o=math.isqrt(r)
        if o*o!=r:o=r
        while o==r:
          v+=1;i=t=0;o=1
          while o==1:t=t*t%r+v;i=i*i%r+v;i=i*i%r+v;o=math.gcd(i-t,r)
        r=o;break
    else:
      t=n
      while not s%r:s//=r;n=r*n+t
      r=s
  print(n, file=a)