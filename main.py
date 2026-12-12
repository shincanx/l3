import os,bisect,glob;os.chdir(os.getenv('MAKEFUN_INPUT_DIR','/input'));i=glob.glob('*n')[0];d=[*map(int,open(i).read().split())][1:];o=''
while d:
 t=[]
 for x in d[1:-~d[0]]:j=bisect.bisect(t,x-1);t[j:j+1]=x,
 d=d[-~d[0]:];o+=f'{len(t)}\n'
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+i[:-2]+'out','w').write(o)
