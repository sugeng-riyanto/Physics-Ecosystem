"""Blender 4.3: orthographic, PBR-rendered ball-and-stick model of water.
Model geometry is illustrative; H-O-H bond angle is exact at 104.5 degrees.
Run: blender -b -t 4 -P r4/render_h2o.py
"""
import bpy, math
from mathutils import Vector
from pathlib import Path
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
scene=bpy.context.scene
scene.render.engine='CYCLES';scene.cycles.samples=96;scene.cycles.use_denoising=False
scene.render.resolution_x=820;scene.render.resolution_y=550;scene.render.resolution_percentage=100
scene.render.film_transparent=True;scene.render.image_settings.file_format='PNG';scene.render.image_settings.color_mode='RGBA'
scene.view_settings.view_transform='AgX'
world=bpy.data.worlds.new("Neutral ambient");world.use_nodes=True;world.node_tree.nodes['Background'].inputs[0].default_value=(.38,.43,.53,1);world.node_tree.nodes['Background'].inputs[1].default_value=.35;scene.world=world
def mat(name,color,roughness):
 m=bpy.data.materials.new(name);m.use_nodes=True;p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*color,1);p.inputs['Roughness'].default_value=roughness;return m
oxy=mat('Oxygen — conventional red',(.68,.028,.038),.29)
hyd=mat('Hydrogen — conventional white',(.83,.91,.97),.3)
bond=mat('Bond model',(.43,.58,.72),.4)
O=Vector((5.9,-3,0))
a=math.radians(104.5/2)
H=[O+Vector((sign*3.7*math.sin(a),-3.7*math.cos(a),0)) for sign in [-1,1]]
assert math.isclose(math.degrees((H[0]-O).angle(H[1]-O)),104.5,abs_tol=0.0001)
def sphere(pos,r,material):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=r,location=pos)
 obj=bpy.context.object;obj.data.materials.append(material)
 for p in obj.data.polygons:p.use_smooth=True
def rod(x,y):
 delta=y-x;bpy.ops.mesh.primitive_cylinder_add(vertices=32,radius=.135,depth=delta.length,location=(x+y)/2)
 obj=bpy.context.object;obj.rotation_euler=delta.to_track_quat('Z','Y').to_euler();obj.data.materials.append(bond)
 for p in obj.data.polygons:p.use_smooth=True
for h in H:rod(O,h);sphere(h,.65,hyd)
sphere(O,1,oxy)
def light(name,pos,power,size,color):
 d=bpy.data.lights.new(name,'AREA');d.energy=power;d.shape='DISK';d.size=size;d.color=color
 ob=bpy.data.objects.new(name,d);scene.collection.objects.link(ob);ob.location=pos;ob.rotation_euler=(O-ob.location).to_track_quat('-Z','Y').to_euler()
light('Soft warm key',(1,2,8),600,5,(1,.93,.83));light('Cool fill',(10,-2,6),250,5,(.75,.86,1));light('Rim',(6,-10,4),160,3,(.8,.91,1))
bpy.ops.object.camera_add(location=(5.9,-4.25,15));cam=bpy.context.object;cam.rotation_euler=(0,0,0);cam.data.type='ORTHO';cam.data.ortho_scale=8.2;scene.camera=cam
scene.render.filepath=str(Path.cwd()/'r4/art/h2o-model.png')
bpy.ops.render.render(write_still=True)
