from glob import*
f=glob('/input/*')[0];a=list(map(int,open(f,'rb').read().split()));i=1;r=[]
for _ in range(a[0]):
 n,m=a[i],a[i+1];i+=2;e=[]
 for j in range(i,i+3*m,3):e.append((a[j+2],a[j],a[j+1]))
 i+=3*m;e.sort();p=list(range(n+1));s=[1]*(n+1);t=c=0
 for w,u,v in e:
  while p[u]!=u:p[u]=p[p[u]];u=p[u]
  while p[v]!=v:p[v]=p[p[v]];v=p[v]
  if u!=v:
   if s[u]<s[v]:u,v=v,u
   p[v]=u;s[u]+=s[v];t+=w;c+=1
   if c==n-1:break
 r.append(str(t if c==n-1 else -1))
open('/output/'+f[7:-3]+'.out','w').write('\n'.join(r))
