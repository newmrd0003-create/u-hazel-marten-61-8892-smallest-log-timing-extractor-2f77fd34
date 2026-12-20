from glob import*
from re import*
f=glob('/input/*')[0]
open('/output/'+f[7:-3]+'.out','w').write(str(sum(map(int,findall(r'took=(\d+)ms',open(f).read())))))