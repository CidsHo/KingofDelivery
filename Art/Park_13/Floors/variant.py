"""P13 office variants. Load via exec with __file__, then call apply(6)..apply(18).
No file open, scene save, translation, controller renaming or automatic application at import time.
"""
from pathlib import Path
import json
import re

_HINGES = {
    i: ('P07 | Swing 12%02d'%i,94.) for i in [1,2,3,4,11,12]
}
_HINGES.update({
    5:('P07 | Swing 1205',91.),6:('P07 | Swing 1206',90.),
    7:('Hinge 1207 | open 96',96.),
    8:('P07 Hinge 1208',95.),9:('P07 Hinge 1209',95.),10:('P07 Hinge 1210',95.)
})
_CHANNELS={i:'CTRL A12_'+({11:'West',12:'Lounge'}.get(i,'12%02d'%i)) for i in _HINGES}
_SURFACES={'Door_Office':'05','Door_Studio':'06','Door_Meeting':'07','Ticket_Shop':'06','Ticket_Alternate':'07'}
_active=None

class _Edits:
    def __init__(self,scene):
        self.scene=scene
        self.history=[]
        self.temporary=[]
    def attr(self,owner,key,value):
        self.history.append((owner,key,getattr(owner,key),False))
        setattr(owner,key,value)
    def item(self,owner,key,value):
        self.history.append((owner,key,owner.get(key),True))
        owner[key]=value
        if hasattr(owner,'update_tag'):owner.update_tag()
    def keep(self,bank,value):
        self.temporary.append((bank,value))
        return value
    def restore(self):
        for owner,key,old,item in reversed(self.history):
            if item:
                if old is None:del owner[key]
                else:owner[key]=old
                if hasattr(owner,'update_tag'):owner.update_tag()
            else:setattr(owner,key,old)
        for bank,value in reversed(self.temporary):
            if value.users==0:bank.remove(value)
        self.history.clear();self.temporary.clear()

def _text(s,edit,info,folder,b):
    # All body changes are restricted to the model's existing typography layer.
    font=edit.keep(b.data.fonts,b.data.fonts.load(str(folder/'Proof.otf'),check_existing=False))
    font.pack();font.filepath='//Proof.otf'
    count=named=0
    for ob in s.objects:
        if ob.type!='FONT':continue
        text=ob.data.body
        new=info['floor'] if text=='12' else re.sub(r'(?<!\d)12(?=0[1-9](?!\d)|1[0-2](?!\d))',info['floor'],text)
        key=ob.get('Key');lang=ob.get('Lang')
        if lang in ('zh','en') and key in info['names']:
            directory=key=='West' and abs(ob.location.y+15.86)<.02
            names=['阅览与影棚','Library / Studio'] if directory else info['names'][key]
            new=names[lang=='en']
            edit.attr(ob.data,'font',font)
            # The plaque has a 310 mm text column. Cap final glyph advances conservatively.
            width=(1.09 if directory else .285)
            used=sum(.64 if ord(c)<128 else 1.02 for c in new)
            edit.attr(ob.data,'size',min(ob.data.size,width/used))
            named+=1
        if new!=text:
            edit.attr(ob.data,'body',new)
            count+=1
    return count,named

def _images(s,edit,level,folder,b):
    # B01 text, icons, base colour and master visibility nodes stay in place.
    images={};materials={}
    for material in b.data.materials:
        if not material.use_nodes:continue
        node=material.node_tree.nodes.get('B01_Data')
        if node is None or node.type!='TEX_IMAGE' or not node.image:continue
        kind=next((k for k in _SURFACES if k+'_Data' in (node.label+' '+node.image.name+' '+node.image.filepath)),None)
        if not kind:continue
        stem=kind+'_'+level+_SURFACES[kind]
        if kind not in images:
            path=folder/'Data'/(stem+'.png')
            tex=edit.keep(b.data.images,b.data.images.load(str(path),check_existing=False))
            tex.name='P13 '+stem
            tex.pack();tex.filepath_raw='//Data/'+path.name
            images[kind]=tex
        edit.attr(node,'image',images[kind])
        materials[material.name]=stem
    return materials

def _interior(s,edit,level,style,b):
    # Restrict material edits to single-user modular meshes, never bind a different shader to a shared room instance.
    names=('Flooring','Modular seats','Desk divider','Rib','Reception','Diptych','Archive','Book','Kraft tube','Plot base','Massing deck','Plinth','Vessel','Roller fabric','Pot','Table','Counter shadow','Acoustic baffle','Oxidized cladding','Leaf 12','Plate','Info board','Trays')
    count=0
    for ob in s.objects:
        if ob.type!='MESH' or not ob.name.startswith('P07 ') or ob.data.users!=1:continue
        if not ob.name[4:].startswith(names):continue
        for slot in ob.material_slots:
            mat=slot.material
            if mat is None or not mat.name.startswith('P07 '):continue
            key=mat.name[4:]
            if key not in style['palette']:continue
            target=b.data.materials.get('P07 '+style['palette'][key])
            if target is None:continue
            edit.attr(slot,'material',target)
            count+=1
    # Replace the 16 individual tower heights on the architectural model only, retaining its original bottom faces.
    ob=s.objects['P07 Concept tower']
    copy=edit.keep(b.data.meshes,ob.data.copy())
    assert len(copy.vertices)==16*8
    for i,h in enumerate(style['heights']):
        z=copy.vertices[i*8].co.z
        for j in range(4,8):copy.vertices[i*8+j].co.z=z+h
    copy.update()
    edit.attr(ob,'data',copy)
    return count

def _lights_and_doors(s,edit,opened,gain,b):
    readings={}
    for i,(hinge,max_angle) in _HINGES.items():
        angle=max_angle if i in opened else 0.
        edit.item(s.objects[hinge],'degree',angle)
        room=s.objects[_CHANNELS[i]]
        factor=gain if i in opened else .12
        # Copy and scale only the level action. Existing light/material drivers and user override still work.
        act=edit.keep(b.data.actions,room.animation_data.action.copy())
        fc=next(f for f in act.fcurves if f.data_path=='["level"]')
        for pt in fc.keyframe_points:
            pt.co.y*=factor;pt.handle_left.y*=factor;pt.handle_right.y*=factor
        fc.update()
        edit.attr(room.animation_data,'action',act)
        edit.item(room,'level',float(fc.evaluate(s.frame_current_final)))
        readings[str(i)]=[angle,factor]
    return readings

def apply(floor):
    """Apply a local floor identity and return its report; this call never writes a blend or moves the floor."""
    global _active
    import bpy as b
    if isinstance(floor,bool) or not re.fullmatch(r'(?:0?[6-9]|1[0-8])',str(floor)):
        raise ValueError('Expected an office level 06–18')
    s=b.context.scene
    if _active is not None:
        if _active.scene==s:_active.restore()
        _active=None
    if 'P13OfficeFloor' in s:
        raise ValueError('Start with the unmodified A donor or reuse the same live variant module.')
    level=f'{int(floor):02}'
    paths=[Path(apply.__code__.co_filename).resolve().parent,Path(globals().get('__file__','variant.py')).resolve().parent]
    if b.data.filepath:paths.append(Path(b.data.filepath).resolve().parent.parent/'Floors')
    folder=next((u for u in paths if (u/'Profiles.json').is_file()),None)
    if folder is None:raise FileNotFoundError('Supply the absolute variant.py path in compile() or __file__.')
    profiles=json.loads((folder/'Profiles.json').read_text(encoding='utf-8'))
    ident,opened=profiles['floors'][level];style=profiles['families'][ident]
    result={'floor':level,'profile':ident,'names':style['names'],'open':opened,'offset_m':round((int(level)-12)*3.6,2)}
    if level=='12':
        b.context.view_layer.update()
        return result
    edits=_Edits(s)
    try:
        result['changed_text'],result['tenant_text']=_text(s,edits,result,folder,b)
        result['data_nodes']=_images(s,edits,level,folder,b)
        result['material_slots']=_interior(s,edits,level,style,b)
        result['controllers']=_lights_and_doors(s,edits,opened,style['gain'],b)
        edits.item(s,'P13OfficeFloor',level);edits.item(s,'P13OfficeProfile',ident)
        edits.item(s,'P13OpenRooms',','.join(level+f'{x:02}' for x in opened))
        b.context.view_layer.update()
        _active=edits
        return result
    except Exception:
        edits.restore();b.context.view_layer.update()
        raise
