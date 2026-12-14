"""在独立副本用 exec 运行。把文件目录传入变量 folder。"""
from pathlib import Path
src = Path(folder)/'摆臂试样.py'
scope = {'__name__': 'gait_module'}
exec(compile(src.read_text(encoding='utf8'),str(src),'exec'),scope)

def run():
    global s, bpy, a, out, revise, Vector
    s, bpy, a, out, revise, Vector = (scope[k] for k in ('s','bpy','a','out','revise','Vector'))
    if not globals().get('only_push'):
        render_views(['ArcRun','ArcWalk'],['side','back'],[0,1])
    revise=scope['push']
    render_views(['ArcRun'],['side','back'],[2])


def render_views(clips, cameras, selected, frames=None):
    old = a.animation_data.action,s.frame_current,s.frame_subframe
    scene=s.copy()
    cam=s.camera.copy()
    cam.data=s.camera.data.copy()
    scene.collection.objects.link(cam)
    scene.camera=cam
    oldhide={n:bpy.data.objects[n].hide_render for n in ('Arc_L','Arc_R','SunWheel')}
    def enum(obj,name,value):
        test=obj.bl_rna.properties[name].enum_items.keys()
        assert value in test,(name,test,value)
        setattr(obj,name,value)
    try:
        for n in oldhide:
            bpy.data.objects[n].hide_render=True
        try: scene.render.engine='BLENDER_WORKBENCH'
        except TypeError as err: print(err);return
        sh=scene.display.shading
        enum(sh,'light','STUDIO')
        enum(sh,'color_type','MATERIAL')
        sh.studio_light='paint.sl'
        sh.show_cavity=True
        sh.show_specular_highlight=False
        scene.render.film_transparent=True
        scene.render.resolution_percentage=100
        scene.render.resolution_x=440
        scene.render.resolution_y=480
        enum(scene.render.image_settings,'color_mode','RGBA')
        enum(cam.data,'type','ORTHO')
        cam.data.ortho_scale=2.06
        for clip in clips:
            source=bpy.data.actions[clip]
            count=int(source.frame_range.y)-1
            a.animation_data.action=source
            candidate=source.copy()
            try:
                revise(source,candidate,count)
                for view in cameras:
                    pos=Vector((5,0,1.18) if view=='side' else (1.62,4.6,1.65))
                    cam.location=pos
                    cam.rotation_euler=(Vector((0,-.055,.895))-pos).to_track_quat('-Z','Y').to_euler()
                    for idx in selected:
                        a.animation_data.action=source if idx==0 else candidate
                        for i in (range(count) if frames is None else frames):
                            s.frame_set(1+i)
                            scene.frame_set(1+i)
                            bpy.context.view_layer.update()
                            scene.render.filepath=str(out/f'{clip}-{view}-{idx}-{i:02d}.png')
                            bpy.ops.render.render(write_still=True,scene=scene.name)
            finally:
                a.animation_data.action=old[0]
                bpy.data.actions.remove(candidate)
    finally:
        for n,h in oldhide.items():bpy.data.objects[n].hide_render=h
        bpy.data.scenes.remove(scene)
        lens=cam.data
        bpy.data.objects.remove(cam,do_unlink=True)
        bpy.data.cameras.remove(lens)
        a.animation_data.action=old[0]
        s.frame_set(old[1],subframe=old[2])

run()
