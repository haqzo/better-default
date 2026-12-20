from scan import *
import csv,json,hashlib
def write(p,rows):
 with p.open('w',newline='',encoding='utf-8-sig') as f:csv.writer(f).writerows(rows)
def rgb(s):
 c=[i/255 for i in bytes.fromhex(s[-6:])]
 return .05+sum(v*(i/12.92 if i<=.04045 else ((i+.055)/1.055)**2.4) for i,v in zip(c,[.2126,.7152,.0722]))
def attrs(x):
 return {y.get('name','')+':'+str(i):''.join(y.itertext()).strip() for i,y in enumerate(x.findall('param'))}|{'ref':x.get('ref','')}
def index(a):
 return {(f.split('/',2)[1] in ['android','better-default-mobile'],f.split('/',2)[2],k):x for (f,k),x in widgets(a).items()}
def check(root,order):
 imgs={};fonts={};cs=set();late=set();assets=[];refs=set();fr=set()
 for f,x in order:
  if x.tag=='constantDef':cs.add(x.get('name'))
  if x.tag=='fontDef':fonts[x.get('name')]=x
  if x.tag=='images':
   if x.get('file'):
    k=x.get('file');p=(root/f).parent/k
    assets.append([f,k,'local' if p.is_file() else 'client' if k.endswith('_lang') else 'unresolved'])
   for y in x:
    for ref in y.xpath('.//@ref'):
     if ref!='none' and ref not in imgs:late.add(ref)
    if y.get('name'):imgs[y.get('name')]=y
  if x.tag=='theme':refs.update(x.xpath('.//image/text()'));fr.update(x.xpath('.//font/text()'))
 unresolved={k for k in refs if k!='none' and k not in imgs and not(k.endswith('*') and any(i.startswith(k[:-1]) for i in imgs))}
 return imgs,fonts,cs,assets,late,unresolved,fr-set(fonts)
def inspect_build(root,out,plat,pal):
 n,b=('default','better-default') if plat=='PC' else ('android','better-default-mobile')
 info=E.parse(str(root/'info.xml'));summary={}
 for scale in ['1x','2x']:
  a=load(P('refs'),n,scale);z=load(root,b,scale)
  wa=index(a);wz=index(z)
  imgs,fonts,cs,assets,late,unresolved,fr=check(root,z)
  stock=check(P('refs'),a)
  assert not late and not fr and not unresolved-stock[5],(late,fr,unresolved-stock[5])
  assert not [r for r in assets if r[-1]=='unresolved']
  for x in info.xpath('//constants/constant'):
   k=x.get('name');vals=set(x.xpath('./whitelist_value/text()'))
   if vals:
    assert {x.get('default_value'),*(p[k] for p in pal.values())}<=vals,k
    if x.get('type') in ['IMAGE','CONSTANT']:assert vals-{'none'}<=(set(imgs) if x.get('type')=='IMAGE' else cs),k
  summary[scale]=dict(images=len(imgs),fonts=len(fonts),assets=len(assets),stock_only_patterns=sorted(unresolved),missing_paths=sorted(set(k[2] for k in wa)-set(k[2] for k in wz)),missing_file_paths=len(set(wa)-set(wz)))
  if scale=='1x':
   rows=[['layer','source','widget','comparison','parameter delta (stock to build)','inherits','direct images','direct fonts']]
   for key in sorted(set(wa)|set(wz)):
    m,f,w=key;aa=attrs(wa[key]) if key in wa else {};bb=attrs(wz[key]) if key in wz else {}
    state='added' if not aa else 'stock only' if not bb else 'same direct values' if aa==bb else 'modified'
    delta=' | '.join(k+' '+aa.get(k,'–')+' → '+bb.get(k,'–') for k in sorted(set(aa)|set(bb)) if aa.get(k)!=bb.get(k))
    rows.append(['mobile' if m else 'base',f,w,state,delta,bb.get('ref'),*[' / '.join(wz[key].xpath('./param/'+v+'/text()')) if key in wz else '' for v in ['image','font']]])
   write(out/'CLIENT-DIFF.csv',rows)
   write(out/'ASSET-MAP.csv',[['file','asset','source']]+assets)
   write(out/'FONT-MAP.csv',[['font','base','colour','states']]+[[k,x.get('ref'),x.get('color'),' | '.join(y.get('if','')+' '+y.get('color','') for y in x.findall('fontParam'))] for k,x in fonts.items()])
   ext=[['extension','target','param','value','stock target','theme target','also set by']]
   slots=defaultdict(set)
   for file in sorted(out.glob('*-r9-*')):
    with ZipFile(file) as zz:
     assert not zz.testzip()
     t=E.fromstring(zz.read('extension.xml'));meta=E.fromstring(zz.read('info.xml'))
     for img in t.xpath('//images/@file'):assert img in zz.namelist(),img
     for x in t.iter('theme'):
      w=path(x)
      for y in x.findall('param'):
       k=y.get('name','');slots[w,k].add(file.name)
       ext.append([file.name,w,k,''.join(y.itertext()).strip(),any(q[2]==w for q in wa),any(q[2]==w for q in wz)])
   for row in ext[1:]:row.append(', '.join(sorted(slots[row[1],row[2]]-{row[0]})))
   write(out/'EXTENSION-MAP.csv',ext)
   summary['extension_parameters']=len(ext)-1
   summary['shared_extension_parameters']=sum(len(s)>1 for s in slots.values())
   summary['review_targets']=sorted(set(x[1] for x in ext[1:] if not x[5]))
   pairs=[['preset','widget','font','ink','assumed surface','ratio','at least 4.5']]
   for key,x in wz.items():
    if not key[1].endswith('broker.xml'):continue
    for font in x.xpath('./param/font/text()'):
     ink=fonts[font].get('color','')
     bg='mn-sumbox' if 'box-double' in key[2] and key[0] else 'mn-button' if 'cell-button' in key[2] else 'mn-input' if '/cell' in key[2] or 'editfield' in key[2] else 'mn-window'
     for name,d in pal.items():
      c=d.get(ink,ink)
      if not c.startswith('#'):continue
      lo,hi=sorted([rgb(c),rgb(d[bg])]);pairs.append([name,key[2],font,ink,bg,round(hi/lo,3),hi/lo>=4.5])
   write(out/'GTL-CONTRAST.csv',pairs)
   summary['gtl_pairs']=len(pairs)-1;summary['gtl_review']=sum(not x[-1] for x in pairs[1:])
 print(plat,summary)
 (out/'COVERAGE.json').write_text(json.dumps(summary,indent=2))
