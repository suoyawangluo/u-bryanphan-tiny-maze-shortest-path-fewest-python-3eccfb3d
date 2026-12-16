o=open;from os import*
I=getenv('MAKEFUN_INPUT_DIR','/input')
f=listdir(I)[0]
t=o(I+'/'+f).read().split()
a='';i=1
while t[i:]:
 R,w=map(int,t[i:i+2]);w+=1;i+=2
 s=list('#'*w+'#'.join(t[i:i+R])+'#'*w);i+=R
 q=[s.index('S')];e=s.index('E');d=0
 while q and s[e]!='#':
  d+=1;q=[j for x in q for j in(x-1,x+1,x-w,x+w)if s[j]!='#'and not s.__setitem__(j,'#')]
 a+=str((d,-1)[s[e]!='#'])+'\n'
o(getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+f[:-2]+'out','w').write(a)