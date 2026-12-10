import glob
from bisect import bisect_left as b
p=glob.glob("/input/*")[0]
a=list(map(int,open(p).read().split()))
t=a[0];k=1;r=[]
for _ in range(t):
 n=a[k];k+=1;d=[]
 for x in a[k:k+n]:
  j=b(d,x)
  if j==len(d):d.append(x)
  else:d[j]=x
 k+=n;r.append(str(len(d)))
open("/output/"+p[7:-3]+".out","w").write("\n".join(r))
