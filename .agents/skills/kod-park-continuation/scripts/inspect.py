#!/usr/bin/env python3
"""Read-only KingofDelivery handoff check. Uses the Python standard library."""
import argparse, json, re, sys
from pathlib import Path

def read_json(path):
    return json.loads(path.read_text(encoding='utf-8-sig')) if path.is_file() else {}

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path.cwd(),help='Repo, extracted distribution, or Art root')
    parser.add_argument('--version',help='Override the progress entry, e.g. P24 or Park_24')
    parser.add_argument('--json',action='store_true')
    args=parser.parse_args()
    base=args.root.expanduser().resolve()
    candidates=(base/'Art',base,base/'KingofDelivery/Art',base/'KingofDelivery',base.parent)
    root=next((p for p in candidates if (p/'Progress.md').is_file()),None)
    if root is None:
        parser.error('Missing Progress.md. Pass a full checkout or extracted full package with --root.')
    text=(root/'Progress.md').read_text(encoding='utf-8-sig')
    match=re.search(r'(?m)^##\s+(?:P|Park_)(\d+)\b',text)
    if args.version:
        match=re.fullmatch(r'(?:P|Park_)?(\d+)',args.version)
    if not match:
        parser.error('No version in progress. Check the latest handoff or pass --version P24.')
    number=int(match.group(1))
    p=root/f'Park_{number:02d}'
    links=read_json(p/'Checks/Links.json')
    meta=read_json(p/'Checks/Hours.json')
    drivers=read_json(p/'Checks/Drivers.json')
    sweep=read_json(p/'Checks/Sweep.json')
    missing=[];errors=[];deps=[]
    def check(f):
        q=f.resolve()
        if root not in q.parents:
            errors.append('outside Art root: '+str(f))
            return
        relative=str(q.relative_to(root))
        if not q.is_file() or q.stat().st_size==0:
            missing.append(relative)
        elif q.suffix=='.blend':
            with q.open('rb') as stream:
                if stream.read(56).startswith(b'version https://git-lfs.github.com/spec/'):
                    missing.append(relative+' (LFS pointer)')
        return relative
    for f in (root/'Progress.md',root/'ProductionStandards.md',root/'District/Work.md',
              p/'README.md',p/'Build.md',p/'Scenes/Park.blend',p/'Checks/Links.json'):
        check(f)
    for record in links.get('libraries',[]):
        if isinstance(record,list) and len(record)==2:
            link,valid=record
            if not valid:errors.append('broken when saved: '+link)
        elif isinstance(record,str):
            link=record
        else:
            errors.append('unsupported link record')
            continue
        deps.append(check(p/link))
    for item in drivers.get('externalImages',[]):check(p/item)
    for report,keys in [(links,['missing','images']),(drivers,['invalid','misses','wrongLinks','missingObjects']),(meta,['issues'])]:
        for key in keys:
            if report.get(key):errors.append(key+' '+str(len(report[key])))
    if not deps:errors.append('no linked blocks listed in Checks/Links.json')
    if sweep.get('minimum',0)<0:errors.append('static path intrusion')
    if number==24:
        for f in ['Kit.md','Review.html','Checks/Hours.json','Checks/Drivers.json','Checks/Sweep.json',
                  'Parts/Index.csv','Parts/Exchange.blend','Parts/GroveMid.blend','Data/Trading.csv',
                  'Data/ShopEvents.csv','Source/build.sh','Source/schedule.py']:
            check(p/f)
        if (meta.get('storeCount'),meta.get('trees'),len(sweep.get('routes',{})))!=(27,549,69):
            errors.append('P24 baseline counts differ from the recorded handoff')
    narrow=sorted(sweep.get('routes',{}).items(),key=lambda item:item[1].get('margin_m',float('inf')))
    data=dict(artRoot=str(root),version=p.name,master=str(p/'Scenes/Park.blend'),
              preview=str(p/'Review.html'),libraries=len(deps),missing=missing,errors=errors,
              recordedOnly=dict(stores=meta.get('storeCount'),treeInstances=meta.get('trees'),
              frames=len(meta.get('frames',{})),routes=len(narrow),minimumMarginM=sweep.get('minimum'),
              narrowest=narrow[0][0] if narrow else None))
    if args.json:print(json.dumps(data,ensure_ascii=False,indent=2))
    else:
        print('Art root',root)
        print('Master',data['master'])
        print('Review',data['preview'])
        print('Referenced libraries',len(deps))
        print('Prior measurements, not a new Blender test',data['recordedOnly'])
        for k in missing:print('MISSING',k)
        for k in errors:print('CHECK',k)
        if not missing and not errors:print('OK  Handoff files and prior reports are consistent.')
    return 1 if missing or errors else 0
if __name__=='__main__':
    sys.exit(main())
