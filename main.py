from re import*;from glob import*
f=glob('/input/*')[0]
open('/output/'+f[7:-2]+'out','w').write(str(sum(map(int,findall(r'took=(\d+)ms',open(f).read())))))
