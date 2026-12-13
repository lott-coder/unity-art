"""After exports, group the asset shelf for the editable source."""
import json,bpy
from mathutils import Vector,Euler
from pathlib import Path
from math import radians
scene=bpy.context.scene
scene.name='Reverse Dawn  |  Railway Library'
def shelf():
    book=json.loads(Path(bpy.path.abspath('//exports/catalog.json')).read_text(encoding='utf8'))
    for i,item in enumerate(book['entries']):
        col=bpy.data.collections[item['name']]
        group=item['group']
        origin=Vector(((i%6)*42,(i//6)*44,0))
        col.instance_offset=origin
        if not col.asset_data:col.asset_mark()
        col.asset_data.author='逆晓列车 · Environment'
        col.asset_data.description=group+' / '+item['name']+' · 1 m · Blender +Y → Unity +Z'
        if not col.asset_data.tags.get(group):col.asset_data.tags.new(group)
        handle=bpy.data.objects.get('Place | '+item['name'])
        if not handle:
            handle=bpy.data.objects.new('Place | '+item['name'],None);col.objects.link(handle)
            handle.empty_display_size=.56;handle.location=origin
            handle['Unity Prefab']=item['name']
            handle['Line direction']='X right, Y forward, Z up'
            for ob in list(col.objects):
                if ob.type!='MESH':continue
                ob.parent=handle;ob.location-=origin
                if group=='Firmament':
                    ob.hide_set(False);ob.hide_render=False
        if group=='Firmament':col.hide_viewport=True;col.hide_render=True
    for im in bpy.data.images:
        if im.packed_file:
            im.filepath_raw='//Paint/'+im.name
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type!='VIEW_3D':continue
            s=a.spaces.active
            s.clip_end=1300
            s.overlay.show_floor=False;s.overlay.show_axis_x=False;s.overlay.show_axis_y=False
            s.overlay.show_extras=False;s.overlay.show_cursor=False
            s.shading.type='SOLID';s.shading.color_type='TEXTURE';s.shading.light='STUDIO'
            s.shading.show_cavity=True;s.shading.show_object_outline=False
            s.region_3d.view_distance=17.46;s.region_3d.view_location=Vector((0,0,-1.69))
            s.region_3d.view_rotation=Euler((radians(67),0,radians(-43))).to_quaternion()
    bpy.context.view_layer.update()
    print('Collection assets:',sum(bool(c.asset_data) for c in bpy.data.collections),'packed:',sum(bool(im.packed_file) for im in bpy.data.images))
shelf()
