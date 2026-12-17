import math
import os

def main():
 d, = os.listdir('/input')
 c=open('/output/'+d[:-2]+'out','w')
 for i in list(map(int, open('/input/'+d)))[1:]:
  n=1
  while i>1:
   t=i
   while 1:
    for a in range(2,min(38,t)):
     b=t-1;r=t&1
     while r==1>b&1:b>>=1;r=pow(a,b,t)
     if t-1>r!=1:break
    else:break
    d=0;r=t
    while r==t:
     d+=1;a=b=0;r=1
     while r==1:b=(b*b+b+d)%t;a=(a*a+a+d)%t;a=(a*a+a+d)%t;r=math.gcd(a-b,t)
    t=r
   b=n
   while not i%t:i//=t;n=t*n+b
  print(n, file=c)
main()