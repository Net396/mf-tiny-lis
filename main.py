from bisect import*
import glob
p=glob.glob('/input/*')[0]
a=list(map(int,open(p).read().split()))
t,i,o=a[0],1,[]
for _ in range(t):
 n=a[i];i+=1;d=[]
 for x in a[i:i+n]:
  j=bisect_left(d,x);d[j:j+1]=[x]
 i+=n;o.append(len(d))
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(map(str,o))+'\n')
