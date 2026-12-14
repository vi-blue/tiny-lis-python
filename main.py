import bisect as b,os
f,=os.listdir('/input');w=open('/output/'+f[:-2]+'out','w').write;a=map(int,open('/input/'+f).read().split()[1:])
for n in a:
 t=[]
 for _ in' '*n:i=b.bisect_left(t,x:=next(a));t[i:i+1]=x,
 w(f'{len(t)}\n')