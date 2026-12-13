from glob import*
f,=glob('/input/*')
a=open(f).read().split();o='';i=1
while a[i:]:
 r,c=map(int,a[i:i+2]);i+=2;c+=1;h='#'*c
 g=h+'#'.join(a[i:i+r])+h;i+=r
 s,e=map(g.find,'SE');s=v={s};d=0
 while s and e not in s:
  s={p+x for p in s for x in(1,-1,c,-c)if g[p+x]!='#'}-v;v|=s;d+=1
 o+=f'{d*(e in s)or-1}\n'
open('/output/'+f[7:-2]+'out','w').write(o)
