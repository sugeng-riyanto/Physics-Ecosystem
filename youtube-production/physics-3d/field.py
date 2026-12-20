import bpy,bmesh,math,random,os,sys
from mathutils import Vector
from math import sin,cos,pi,sqrt
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
S=bpy.context.scene
S.render.engine='CYCLES'; S.cycles.samples=5; S.cycles.use_denoising=False; S.cycles.max_bounces=2
S.render.resolution_x=800; S.render.resolution_y=450;S.render.resolution_percentage=100
S.render.fps=12;S.frame_start=1;S.frame_end=132
S.render.image_settings.file_format='PNG'
S.render.film_transparent=False; S.render.use_persistent_data=True
S.eevee.taa_render_samples=5
S.world.color=(.30,.39,.55)
S.world.use_nodes=True
world=S.world.node_tree
world.nodes.get('Background').inputs[0].default_value=(.27,.43,.70,1)
world.nodes.get('Background').inputs[1].default_value=.65
S.view_settings.view_transform='AgX'
def mat(name,c,rough=.7):
 m=bpy.data.materials.new(name);m.diffuse_color=(*c,1);m.use_nodes=True
 p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*c,1);p.inputs['Roughness'].default_value=rough;return m
def assign(o,m):o.data.materials.append(m);return o
def box(name,xyz,scale,m):
 bpy.ops.mesh.primitive_cube_add(size=1,location=xyz);o=bpy.context.object;o.name=name;o.dimensions=scale;return assign(o,m)
def tube(name,a,b,r,m,sides=12):
 a,b=Vector(a),Vector(b);v=b-a
 bpy.ops.mesh.primitive_cylinder_add(vertices=sides,radius=r,depth=v.length,location=(a+b)/2)
 o=bpy.context.object;o.name=name;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();return assign(o,m)
def path(name,points,r,m):
 d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=1;d.bevel_depth=r;d.bevel_resolution=1
 l=d.splines.new('POLY');l.points.add(len(points)-1)
 for q,p in zip(l.points,points):q.co=(*p,1)
 o=bpy.data.objects.new(name,d);S.collection.objects.link(o);return assign(o,m)
def lawn(name,a,b):
 m=mat(name,a,.92); nt=m.node_tree;p=nt.nodes.get('Principled BSDF')
 coord=nt.nodes.new('ShaderNodeTexCoord'); noise=nt.nodes.new('ShaderNodeTexNoise');nt.links.new(coord.outputs['Object'],noise.inputs['Vector']);noise.inputs['Scale'].default_value=32;noise.inputs['Detail'].default_value=2
 ramp=nt.nodes.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].position=.16;ramp.color_ramp.elements[1].position=.85
 ramp.color_ramp.elements[0].color=(*a,1);ramp.color_ramp.elements[1].color=(*b,1)
 nt.links.new(noise.outputs['Fac'],ramp.inputs[0]);nt.links.new(ramp.outputs[0],p.inputs['Base Color'])
 bump=nt.nodes.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.3;bump.inputs['Distance'].default_value=.016
 nt.links.new(noise.outputs['Fac'],bump.inputs['Height']);nt.links.new(bump.outputs[0],p.inputs['Normal']);return m
gr=[lawn('Freshly cut grass A',(.024,.100,.017),(.112,.285,.045)),lawn('Freshly cut grass B',(.016,.076,.012),(.082,.205,.035))]
for i in range(14):box('Mown stripe',(i*7-22,0,-.06),(7.02,66,.12),gr[i%2])
chalk=mat('Chalk',(.86,.89,.79),.88); post=mat('White aluminum',(.93,.96,.97),.28); net=mat('Goal net',(.77,.79,.78),.82)
for yy in (-25,25):box('Touchline',(24,yy,.014),(58,.105,.022),chalk)
for xx in (-5,53):box('Goal line',(xx,0,.014),(.105,50,.022),chalk)
box('Halfway line',(24,0,.014),(.11,50,.026),chalk)
path('Center circle',[(24+9.15*cos(i*2*pi/88),9.15*sin(i*2*pi/88),.025) for i in range(89)],.038,chalk)
for p,q in [((37,-10,.02),(53,-10,.02)),((37,10,.02),(53,10,.02)),((37,-10,.02),(37,10,.02))]:tube('Penalty area',p,q,.042,chalk)
# Visible training goal in background, facing the field.
gx=30;gy=5;w=3.66;h=2.44;dd=1.85
for u,v in [((gx,gy-w,0),(gx,gy-w,h)),((gx,gy+w,0),(gx,gy+w,h)),((gx,gy-w,h),(gx,gy+w,h)),((gx,gy-w,0),(gx+dd,gy-w,0)),((gx,gy+w,0),(gx+dd,gy+w,0))]:tube('Goal frame',u,v,.057,post)
for i in range(25):
 y=gy-w+i*2*w/24
 path('Net upright',[(gx,y,h),(gx+dd,y,0)],.009,net)
for i in range(1,9):
 z=h*i/9;x=gx+dd*(1-z/h)
 path('Net mesh',[(x,gy-w,z),(x,gy+w,z)],.008,net)
# Low grandstand beyond the grass.
concrete=mat('Concrete',(.23,.27,.31)); seats=[mat('Navy seats',(.027,.076,.14)),mat('Blue seats',(.053,.18,.30))]
for j in range(5):
 box('Bleacher row',(20,25.8+j*1.0,.26+j*.34),(63,.98,.50+j*.65),concrete)
 for i in range(41):
  x=-10+i*1.5
  if i%13 not in (0,): box('Seat backs',(x,25.48+j,.55+j*.61),(1.17,.20,.34),seats[(j+i//11)%2])
# Match ball: leather plus projected pentagonal panels over a round base.
white=mat('Stitched ivory leather',(.91,.90,.83),.45);black=mat('Dark pentagon panels',(.017,.022,.027),.53)
radius=.11
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=radius)
ball=assign(bpy.context.object,white);ball.name='Size-five football'
for f in ball.data.polygons:f.use_smooth=True
bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1)
for v in bm.verts:
 n=v.co.normalized(); a=n.cross(Vector((0,0,1)))
 if a.length<.01:a=n.cross(Vector((0,1,0)))
 a.normalize();b=n.cross(a)
 ns=[e.other_vert(v).co.normalized() for e in v.link_edges]
 ns.sort(key=lambda u:math.atan2(u.dot(b),u.dot(a)))
 pts=[(n*.69+u*.31).normalized() for u in ns];center=n
 verts=[center*.1114];faces=[]
 for ring in (1/3,2/3,1):
  for u in pts:verts.append((center*(1-ring)+u*ring).normalized()*.1114)
 for j in range(5):
  k=(j+1)%5
  faces.append((0,1+j,1+k))
  for z in range(2):
   u=1+5*z
   faces.extend([(u+j,u+5+j,u+5+k),(u+j,u+5+k,u+k)])
 mesh=bpy.data.meshes.new('Pentagon');mesh.from_pydata(verts,[],faces);mesh.update()
 o=bpy.data.objects.new('Leather panel',mesh);S.collection.objects.link(o);o.parent=ball;assign(o,black)
 for f in mesh.polygons:f.use_smooth=True
bm.free()
sun=bpy.data.lights.new('Afternoon sunlight','SUN');sun.energy=2.2;sun.angle=.13
o=bpy.data.objects.new('Afternoon sunlight',sun);S.collection.objects.link(o);o.rotation_euler=(.48,-.52,-.5)
S.render.image_settings.color_mode='RGB'
camd=bpy.data.cameras.new('Sideline tracking');cam=bpy.data.objects.new('Sideline tracking',camd);S.collection.objects.link(cam);S.camera=cam
camd.lens=41
ux=uy=15/sqrt(2);g=9.81;T=2*uy/g;apex=T/2
def pos(t):return (ux*t,-2,radius+max(0,uy*t-.5*g*t*t))
curve=mat('Teaching overlay turquoise',(.052,.88,.75),.4)
pp=curve.node_tree.nodes.get('Principled BSDF');pp.inputs['Emission Color'].default_value=(.028,.70,.38,1);pp.inputs['Emission Strength'].default_value=.62
trail=path('Movement trail',[pos(T*j/100) for j in range(101)],.033,curve)
amber=mat('G acceleration marker',(.97,.57,.07),.5)
xy=pos(apex);a=(xy[0],xy[1],xy[2]-.20);b=(xy[0],xy[1],xy[2]-1.64)
arrow=[tube('Gravity arrow',a,b,.025,amber)]
bpy.ops.mesh.primitive_cone_add(vertices=14,radius1=.100,radius2=0,depth=.27,location=(b[0],b[1],b[2]-.11));o=bpy.context.object;o.rotation_euler.x=pi;arrow.append(assign(o,amber))
def anim(scene, *args):
 q=(scene.frame_current-1)/scene.render.fps
 t=0 if q<1.0 else (q-1)*apex/3.10 if q<4.10 else apex if q<6.25 else min(T,apex+(q-6.25)*apex/3.10)
 ball.location=pos(t);ball.rotation_euler=(.4*t,3.6*t,.26*t)
 trail.data.bevel_factor_end=max(0.001,t/T);trail.hide_render=t<.015
 for ob in arrow:ob.hide_render=not 4.10<=q<6.25
 # Side tracking with slight parallax; ball height is not camera-motion induced.
 x,_,z=ball.location
 cam.location=(x-5.3,-10.0,2.5+z*.52)
 cam.rotation_euler=(Vector((x+1.12,-2.0,max(1.03,z*.79)))-cam.location).to_track_quat('-Z','Y').to_euler()
 camd.lens=41-3*min(1,t/T)
 if q>=9.35:
  cam.location=(12,-30,11.5)
  cam.rotation_euler=(Vector((11,-2,2.55))-cam.location).to_track_quat('-Z','Y').to_euler()
  camd.lens=35
bpy.app.handlers.frame_change_pre.clear();bpy.app.handlers.frame_change_pre.append(anim)
out=os.environ['SOCCER_OUT'];S.render.filepath=os.path.join(out,'frames','frame-')
os.makedirs(os.path.dirname(S.render.filepath),exist_ok=True)
if os.environ.get('SOCCER_WIDE'):
 S.frame_set(122);S.render.filepath=os.path.join(out,'end-wide.png');bpy.ops.render.render(write_still=True)
elif os.environ.get('SOCCER_TEST'):
 S.frame_set(62);S.render.filepath=os.path.join(out,'test.png');bpy.ops.render.render(write_still=True)
else:
 import shutil
 holds={}
 for f in range(1,133):
  t=(f-1)/12
  key='start' if t<1 else 'peak' if 4.10<=t<6.25 else 'end' if t>=9.35 else None
  fp=os.path.join(out,'frames',f'frame-{f:04d}.png')
  if os.path.getsize(fp)>2000 if os.path.exists(fp) else False:continue
  if key and key in holds:shutil.copyfile(holds[key],fp);continue
  S.frame_set(f);S.render.filepath=fp
  bpy.ops.render.render(write_still=True)
  if key:holds[key]=fp
