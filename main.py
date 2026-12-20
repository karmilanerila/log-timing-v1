import re,os
g,=os.listdir('/input');print(sum(map(int,re.findall(r'took=(\d+)ms',open('/input/'+g).read()))),file=open('/output/'+g[:-2]+'out','w'))