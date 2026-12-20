from scan import *
from PIL import Image
import re
def inspect(order,root):
 bad=[];cnt=0
 for f,x in order:
  if x.tag!='images' or not x.get('file','').endswith('.png'):continue
  p=(root/f).parent/x.get('file')
  with Image.open(p) as im:W,H=im.size;im.verify()
  for y in x.xpath('.//*[@xywh]'):
   if not re.fullmatch(r'\d+,\d+,\d+,\d+',y.get('xywh').replace(' ','')):continue
   a,b,w,h=map(int,y.get('xywh').split(','));cnt+=1
   if a+w>W or b+h>H:bad.append([f,x.get('file'),y.get('name'),W,H,y.get('xywh')])
 return cnt,bad
if __name__=='__main__':
 for plat,n in [('PC','better-default'),('Mobile','better-default-mobile')]:
  for s in ['1x','2x']:
   root=P('rev')/plat;cnt,bad=inspect(load(root,n,s),root);print(plat,s,cnt,len(bad),bad[:2])
