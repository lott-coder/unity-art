import bpy
tree=bpy.data.materials["Ginkgo"].node_tree
bs=next(n for n in tree.nodes if n.type=='BSDF_PRINCIPLED')
leaves=next(n for n in tree.nodes if n.type=='TEX_IMAGE')
tree.links.new(leaves.outputs['Alpha'],bs.inputs['Alpha'])
mix=next(n for n in tree.nodes if n.type=='MIX_RGB')
tree.links.new(next(n for n in tree.nodes if n.type=="VERTEX_COLOR").outputs[0],bs.inputs["Base Color"])
window=bpy.data.materials.new("Glazing");window.use_nodes=True
bs=next(n for n in window.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
bs.inputs['Base Color'].default_value=(.46,.694,.764,1)
bs.inputs['Roughness'].default_value=.21
bs.inputs['Alpha'].default_value=.171
me=bpy.data.objects['TunnelMouth'].data;me.materials.append(window)
for poly in me.polygons:
 if me.uv_layers[0].data[poly.loop_start].uv.x>1.5:poly.material_index=len(me.materials)-1
from pathlib import Path
src=Path('D:/DevelopTools/Unity资深美术/项目/开放都市/制作/站前街区/海风精修/源件')
for n in ['GlassArc','Breakwater','StoneShade','EveningDepth','InteriorField']:
 im=bpy.data.images.load(str(src/(n+'.png')));im.pack();im.use_fake_user=True
bpy.context.scene['Delivery']='Unity 2021.3.53f1 | StationDistrict | Paint + UVMap + SurfaceAndAO. Use the matching materials in Unity for illumination, probes and motion.'
print(sum(1 for i in bpy.data.images if i.packed_file),'packed images')
