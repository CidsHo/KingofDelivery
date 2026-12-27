import ctypes as ct,sys
from pathlib import Path
from io import BytesIO
from PIL import Image
def picture(src,w,h,output):
 v=ct.c_void_p;i=ct.c_int
 def call(lib,name,result,*args):
  f=getattr(ct.CDLL(lib),name);f.restype=result;f.argtypes=list(args);return f
 def cairo(name,t,*a):return call('libcairo.so.2',name,t,*a)
 def rsvg(name,t,*a):return call('librsvg-2.so.2',name,t,*a)
 src=src.replace('<svg ',f'<svg width="{w}" height="{h}" ',1).replace('system-ui,sans-serif','Noto Sans CJK SC').encode()
 dest=cairo('cairo_image_surface_create',v,i,i,i)(0,w,h)
 ctx=cairo('cairo_create',v,v)(dest)
 ptr=rsvg('rsvg_handle_new_from_data',v,ct.c_char_p,ct.c_size_t,v)(src,len(src),None)
 assert ptr and rsvg('rsvg_handle_render_cairo',i,v,v)(ptr,ctx)
 assert cairo('cairo_surface_write_to_png',i,v,ct.c_char_p)(dest,str(output).encode())==0
