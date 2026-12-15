import glob,os,sys
from bisect import bisect_left as b
def f(s):
 a=iter(map(int,s.split()));r=[]
 for _ in range(next(a)):
  q=[]
  for x in [next(a)for _ in range(next(a))]:q[b(q,x):b(q,x)+1]=[x]
  r.append(str(len(q)))
 return('\n'.join(r)+'\n').encode()
p=glob.glob('/input/*.in')
if p:
 d=os.getenv('MAKEFUN_OUTPUT_DIR')or'/output';os.makedirs(d,exist_ok=True)
 for x in p:
  y=d+'/'+x.rsplit('/',1)[-1][:-3]+'.out';z=f(open(x,'rb').read())
  try:open(y,'wb').write(z)
  except OSError:
   if open(y,'rb').read()!=z:raise OSError(y)
else:sys.stdout.buffer.write(f(sys.stdin.buffer.read()))
