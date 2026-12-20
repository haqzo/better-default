from pathlib import Path as P
from lxml import etree as E
from collections import defaultdict, Counter
from zipfile import ZipFile
from io import BytesIO
def load(root,d,scale='1x'):
 order=[];trees={}
 def visit(f):
  f=f.resolve()
  if f in trees:return
  trees[f]=t=E.parse(str(f))
  for x in t.getroot():
   if x.tag=='include':
    k=x.get('filename')
    if k in ['ui_kit','hud_controls']:visit(f.parent/(f'ui/{scale}/ui.xml' if k=='ui_kit' else f'hud/{scale}/hud.xml'))
    else:visit(f.parent/k)
   elif isinstance(x.tag,str):order.append((str(f.relative_to(root.resolve())),x))
 visit((root/d if (root/d/'theme.xml').is_file() else root/'themes'/d)/'theme.xml')
 return order
def path(x):return '/'.join(z.get('name','') for z in [*list(x.iterancestors('theme'))[::-1],x])
def widgets(order):return {(f,path(y)):y for f,x in order if x.tag=='theme' for y in x.iter('theme')}
if __name__=='__main__':
 for plat,n,b in [('PC','default','better-default'),('Mobile','android','better-default-mobile')]:
  a=load(P('refs'),n);z=load(P('rev')/plat,b)
  wa=widgets(a);wz=widgets(z)
  missing=set(k for f,k in wa)-set(k for f,k in wz)
  print(plat,len(wa),len(wz),len(missing),sorted(missing)[:10])
  names=set();bad=set();refs=set()
  for f,x in z:
   if x.tag=='images':
    for y in x:
     for ref in y.xpath('.//@ref'):
      if ref not in names:bad.add(ref)
     if y.get('name'):names.add(y.get('name'))
   if x.tag=='theme':refs.update(x.xpath('.//image/text()'))
  print('late',len(bad&names),sorted(bad&names)[:9],'missing',len(bad-names),sorted(bad-names)[:8])
  print('widgets missing',[k for k in sorted(refs-names) if '*' not in k][:16])
