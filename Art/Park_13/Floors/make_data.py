"""Build grade schedules, address tables, an editable Chinese/English font subset and numeric overlays."""
import csv,json,os,string,subprocess,sys,tempfile
from pathlib import Path
BASE=Path(__file__).resolve().parent
def schedules():
    catalog=json.loads((BASE/'Profiles.json').read_text())
    ceilings=[]
    with (BASE/'Rooms.csv').open('w',encoding='utf-8-sig',newline='') as f:
        csvout=csv.writer(f,lineterminator='\n')
        csvout.writerow('Floor TargetZ_m Room TypeKey Tenant_zh-CN Tenant_en Open Angle_deg FixtureGain AddressStatus'.split())
        for level,(profile,opened) in catalog['floors'].items():
            row=catalog['families'][profile];names={**row['names'],**catalog['common']}
            height=round(25.2+(int(level)-6)*3.6,2)
            for suffix,key in catalog['id_to_key'].items():
                index=int(suffix);isopen=index in opened
                angle={5:91,6:90,7:96,8:95,9:95,10:95}.get(index,94)
                csvout.writerow([level,height,level+suffix,key,*names[key],int(isopen),angle if isopen else 0,row['gain'] if isopen else .12,'original' if level=='12' else 'draft'])
            ceilings.append([level,height,round(height-46.8,2),profile,row['label'],' '.join(level+f'{j:02}' for j in opened),' '.join(level+f'{j:02}' for j in range(1,13) if j not in opened),row['gain']])
    with (BASE/'Floors.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow('Floor TargetZ_m ZOffset_m Profile Name Open Closed Gain'.split());w.writerows(ceilings)
def font():
    from fontTools.ttLib import TTFont
    from fontTools import subset
    path=os.environ.get('KOD_FONT_REGULAR','/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc')
    ft=TTFont(path,fontNumber=2)
    val=(BASE/'Profiles.json').read_text()+string.ascii_letters+string.digits+' 阅览与影棚楼层项目部 /-'
    assert set(map(ord,val.replace('\n','')))<=ft.getBestCmap().keys()
    opts=subset.Options();opts.name_IDs=[0,1,2,3,4,5,6,13,14]
    cut=subset.Subsetter(options=opts);cut.populate(text=val);cut.subset(ft)
    names={1:'KOD A Proof',3:'KOD-A-Proof-Regular',4:'KOD A Proof Regular',6:'KOD-A-Proof-Regular'}
    for rec in ft['name'].names:
        if rec.nameID in names:rec.string=names[rec.nameID].encode(rec.getEncoding())
    if 'CFF ' in ft:
        cff=ft['CFF '].cff;cff.fontNames[0]=names[6];d=cff.topDictIndex[0];d.FamilyName=names[1];d.FullName=names[4]
    ft.save(BASE/'Proof.otf')
def overlays():
    # B01 typeset.py numbers only. Door graphic, functional text and background are preserved separately.
    folder=BASE/'Data';folder.mkdir(exist_ok=True)
    manifest=[]
    with tempfile.TemporaryDirectory() as tmp:
        jobs=[]
        for i in range(6,19):
            if i==12:continue
            for suffix,kind,ticket in [('05','Door_Office',''),('06','Door_Studio',''),('07','Door_Meeting',''),('06','Ticket_Shop','036'),('07','Ticket_Alternate','037')]:
                code=f'{i:02}'+suffix;stem=kind+'_'+code
                w,h=(700,1100) if ticket else (1056,480)
                entries=[(434.5,353,202,'#192E30',ticket),(520,526.5,98,'#FFF3D9',code)] if ticket else [(712.5,237,219,'#FFF3D9',code)]
                txt=''.join(f'<text x="{x}" y="{y}" font-size="{size}" fill="{c}">{v}</text>' for x,y,size,c,v in entries)
                svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><g font-family="Noto Sans CJK SC" font-weight="700" text-anchor="middle">{txt}</g></svg>'
                path=Path(tmp)/(stem+'.svg');path.write_text(svg);jobs.append(str(path))
                manifest.append([kind,code,ticket,'Data/'+stem+'.png',w,h])
        # Run one renderer and keep only final transparent overlays in the package.
        subprocess.run(['inkscape','--export-type=png',*jobs],check=True,stdout=subprocess.DEVNULL)
        for path in jobs:
            png=Path(path).with_suffix('.png')
            assert png.stat().st_size>600
            (folder/png.name).write_bytes(png.read_bytes())
    with (BASE/'Data.csv').open('w',newline='') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['Surface','Address','Ticket','File','W','H']);w.writerows(manifest)
if __name__=='__main__':
    schedules()
    if '--tables' not in sys.argv:font();overlays()
