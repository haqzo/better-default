"""Read-only local comparison of an extracted PokeMMO theme with an extracted client."""
from audit import *
from bounds import inspect
import argparse
def verify(client,theme,platform,extdir,destination):
 info=E.parse(str(theme/'info.xml'))
 mobile=platform=='Mobile'
 opt=next(t for t in info.xpath('//themes/theme') if (t.get('is_mobile','false')=='true')==mobile)
 b=opt.get('path').strip('/');n='android' if mobile else 'default'
 report={};problems=[]
 for scale in ('1x','2x'):
  stock=load(client,n,scale);order=load(theme,b,scale)
  orig=check(client,stock);imgs,fonts,cs,asset,late,unresolved,fr=check(theme,order)
  missing=sorted({w for _,w in widgets(stock)}-{w for _,w in widgets(order)})
  failed=[r for r in asset if r[-1]=='unresolved']
  cnt,bad=inspect(order,theme) if not failed else (0,[])
  errors=dict(missing_paths=missing,missing_assets=failed,late_image_refs=sorted(late),missing_fonts=sorted(fr),missing_font_bases=sorted({x.get('ref') for x in fonts.values() if x.get('ref')}-set(fonts)),new_unresolved=sorted(unresolved-orig[5]),atlas_faults=bad)
  report[scale]=dict(stock_paths=len(widgets(stock)),theme_paths=len(widgets(order)),atlas_checks=cnt,inherited_patterns=sorted(unresolved&orig[5]),errors=errors)
  problems.extend(k for k,v in errors.items() if v)
 entries=opt.xpath('./constants/constant');keys={x.get('name') for x in entries}
 presets=opt.xpath('.//constants_preset');bad=[]
 for p in presets:
  if {x.get('name') for x in p if x.tag=='constant'}!=keys:bad.append(p.get('name'))
 report['incomplete_presets']=bad
 if bad:problems.append('incomplete presets')
 slots=defaultdict(set);targets=[];names=set()
 for f in sorted(extdir.iterdir()):
  if f.suffix not in ['.mod','.zip']:continue
  with ZipFile(f) as z:
   if 'info.xml' not in z.namelist():continue
   meta=E.fromstring(z.read('info.xml'))
   for ex in meta.xpath('//theme_extension'):
    if (ex.get('is_mobile','false')=='true')!=mobile:continue
    source=E.fromstring(z.read(ex.get('path')))
    for x in ex.xpath('./constants/constant'):
     k=x.get('name')
     if k in names or k in keys:problems.append('constant collision '+k)
     names.add(k)
    for x in source.iter('theme'):
     w=path(x)
     for y in x.findall('param'):
      key=w+' :: '+y.get('name','');slots[key].add(f.name)
      targets.append([f.name,key,w in {k for g,k in widgets(stock)},w in {k for g,k in widgets(order)}])
 report['extension_targets']=targets
 report['collisions']={k:sorted(v) for k,v in slots.items() if len(v)>1}
 if report['collisions'] or any(not r[-1] for r in targets):problems.append('extension review')
 report['review']=problems
 destination.write_text(json.dumps(report,indent=2))
 print(platform,len(targets),'overrides',problems)
 return bool(problems)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 for name in ['client','theme','extensions','report']:p.add_argument(name,type=P)
 p.add_argument('--mobile',action='store_true');a=p.parse_args()
 raise SystemExit(verify(a.client,a.theme,'Mobile' if a.mobile else 'PC',a.extensions,a.report))
