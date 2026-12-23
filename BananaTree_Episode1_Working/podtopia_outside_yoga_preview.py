import bpy, math, random
from mathutils import Vector
from math import sin, cos, pi

# PodTopia outdoor yoga â€” 3D proof-of-concept
random.seed(12)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.meshes, bpy.data.cameras, bpy.data.lights):
    pass

def mat(name, color, metallic=0, rough=.55, emission=0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    bs=m.node_tree.nodes.get('Principled BSDF'); bs.inputs['Base Color'].default_value=(*color,1)
    bs.inputs['Metallic'].default_value=metallic; bs.inputs['Roughness'].default_value=rough
    if emission:
        bs.inputs['Emission Color'].default_value=(*color,1); bs.inputs['Emission Strength'].default_value=emission
    return m
navy=mat('PodTopia midnight blue',(0.018,.035,.105),.15)
ground=mat('Soft moss grass',(.035,.17,.105))
green=mat('Banana leaf green',(.12,.34,.09))
leaflight=mat('Leaf highlights',(.35,.58,.12))
bark=mat('Banana trunk',(.35,.22,.08))
gold=mat('Warm banana gold',(1,.58,.045),.12)
yellow=mat('Cana yellow',(1,.66,.04),.05)
black=mat('Cana black',(.018,.025,.04),.1)
cream=mat('Sweater cream',(.82,.76,.62))
blue=mat('Buasmis blue',(.025,.18,.62),.1)
darkblue=mat('Buasmis navy',(.018,.045,.12),.1)
skin=mat('Warm skin',(.68,.39,.24))
hair=mat('Chestnut hair',(.12,.045,.018))
hairlight=mat('Hair glints',(.24,.085,.025))
white=mat('Robot porcelain',(.82,.9,.98),.15,.25)
screen=mat('Robot face glass',(.008,.018,.04),.2,.15)
cyan=mat('Robot cyan glow',(.03,.65,1),.1,.2,2)
red=mat('Scarf red',(.68,.035,.055))
scarfgreen=mat('Scarf green',(.04,.28,.12))
purple=mat('Ghost violet',(.22,.08,.55),.2,.25,1.3)
fireorange=mat('Campfire amber',(1,.19,.025),.05,.25,2)
lightmat=mat('Lantern warm',(1,.55,.1),.05,.25,2)
textmat=mat('Neon lettering',(.1,.8,1),0,.25,2)

def apply(obj, material):
    if material: obj.data.materials.append(material)
    return obj
def uv(name, loc, scale, material, seg=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, radius=1, location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; return apply(o,material)
def cube(name, loc, scale, material, bevel=.08):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name; o.dimensions=scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        mod=o.modifiers.new('Soft rounded edges','BEVEL'); mod.width=bevel; mod.segments=3
        o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
    return apply(o,material)
def cyl(name, loc, radius, depth, material, vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name
    mod=o.modifiers.new('Soft edges','BEVEL'); mod.width=.06; mod.segments=3
    o.modifiers.new('Weighted normals','WEIGHTED_NORMAL')
    return apply(o,material)
def torus(name, loc, major, minor, material, rot=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, major_segments=36, minor_segments=10, location=loc)
    o=bpy.context.object; o.name=name
    if rot: o.rotation_euler=rot
    return apply(o,material)
def cone_between(name,a,b,r1,r2,material):
    mid=(Vector(a)+Vector(b))/2; direction=Vector(b)-Vector(a)
    bpy.ops.mesh.primitive_cone_add(vertices=24, radius1=r1, radius2=r2, depth=direction.length, location=mid)
    o=bpy.context.object; o.name=name; o.rotation_euler=direction.to_track_quat('Z','Y').to_euler()
    return apply(o,material)
def text_obj(body, loc, size, material, align='CENTER'):
    cu=bpy.data.curves.new(body,'FONT'); cu.body=body; cu.size=size; cu.align_x=align; cu.extrude=.012; cu.bevel_depth=.003
    ob=bpy.data.objects.new(body,cu); bpy.context.collection.objects.link(ob); ob.location=loc; apply(ob,material); return ob

# World, ground, PodTopia skyline
world=bpy.data.worlds.new('PodTopia blue hour'); bpy.context.scene.world=world
world.use_nodes=True; world.node_tree.nodes['Background'].inputs[0].default_value=(.012,.025,.09,1); world.node_tree.nodes['Background'].inputs[1].default_value=.35
cube('Wide grassy plaza',(0,1,-.35),(34,25,.6),ground, .25)
for i in range(13):
    x=-10+i*1.7; h=random.uniform(2.8,6.5); w=random.uniform(1.1,1.55)
    b=cube('Podcast studio tower',(x,7,h/2-.1),(w,1.2,h),navy,.12)
    for j in range(int(h*1.5)):
        wx=x+random.uniform(-.42,.42); wy=6.37; wz=.5+j*.55
        cube('Glowing studio window',(wx,wy,wz),(.13,.035,.22),lightmat if random.random()>.35 else textmat,.015)
for x in (-8,8):
    cyl('City antenna',(x,7,5.2),.06,2.2,lightmat)
    uv('Antenna beacon',(x,7,6.3),(.13,.13,.13),lightmat)
cube('PodTopia welcome sign',(0,6.0,4.25),(6.2,.25,1.05),darkblue,.18)
text_obj('PODTOPIA',(0,5.84,4.3),.62,textmat)
text_obj('THE CITY OF AI & PODCAST GENERATORS',(0,5.82,3.91),.16,cream)

# Decorative trees and path lights
for x in (-10,-7,7,10):
    cyl('Evergreen trunk',(x,1.5,1.15),.22,2.3,bark)
    for j in range(3):
        uv('Evergreen canopy',(x,1.5,2+j*.65),(1.15-j*.17,1.0-j*.15,1.0),green)
for x in (-6,-4,4,6):
    cyl('Path light post',(x,-1,.7),.06,1.4,black)
    uv('Path light',(x,-1,1.45),(.19,.19,.19),lightmat)

# Banana tree, central rear feature
cyl('Banana tree trunk',(-.2,2,1.45),.38,2.9,bark,40)
for i,ang in enumerate([-2.8,-2.25,-1.7,-1.15,-.6,.0,.55]):
    length=2.1 if i%2 else 2.4
    end=(-.2+cos(ang)*length,2+sin(ang)*length*.5,3.1+random.uniform(-.15,.5))
    cone_between('Broad banana leaf',(-.2,2,2.9),end,.18,.55,green if i%2 else leaflight)
    uv('Leaf tip',end,(.1,.12,.12),green)
for i in range(5):
    z=1.2+i*.32
    uv('Banana bunch',(.35,1.75,z),(.23,.18,.48),gold)
# little flower
uv('Purple banana flower',(.25,1.7,3.0),(.24,.22,.28),purple)

# yoga mats and small camp lantern/fire bowl
for x,ma in [(-2.35,yellow),(2.35,blue)]:
    cube('Yoga mat',(x,-1.45,.03),(2.0,2.4,.08),ma,.13)
cyl('Fire bowl',(0,-3.25,.3),.7,.38,bark)
for i in range(7):
    a=i*2*pi/7
    cone_between('Campfire flame',(cos(a)*.18,-3.25+sin(a)*.18,.4),(cos(a)*.1,-3.25+sin(a)*.1,1.25+random.random()*.3),.17,.025,fireorange)
uv('Fire core',(0,-3.25,.85),(.28,.28,.45),lightmat)

# Host character maker: simplified 3D stylized models, costume palette and iconic accessories
def host(name,x,maincolor,accent,kind):
    # seated cross-legged base, torso and head
    uv(name+' left folded leg',(x-.42,-1.55,.34),(.62,.3,.23),black if kind=='cana' else darkblue)
    uv(name+' right folded leg',(x+.42,-1.55,.34),(.62,.3,.23),black if kind=='cana' else darkblue)
    uv(name+' torso',(x,-1.22,1.18),(.63,.38,.78),black if kind=='cana' else darkblue)
    # hoodie/jacket front panel
    cube(name+' front jacket',(x,-1.59,1.2),(.82,.12,.85),maincolor,.16)
    uv(name+' neck',(x,-1.2,1.91),(.2,.2,.22),skin)
    uv(name+' face',(x,-1.2,2.38),(.57,.46,.67),skin,32,24)
    # eyes and smile, on front plane
    for ex in (-.2,.2):
        uv(name+' eye',(x+ex,-1.62,2.47),(.055,.035,.08),black,16,12)
    # smile curve
    cu=bpy.data.curves.new(name+' smile','CURVE'); cu.dimensions='3D'; cu.bevel_depth=.025; cu.bevel_resolution=3
    sp=cu.splines.new('POLY'); sp.points.add(12)
    for i,p in enumerate(sp.points):
        xx=(i/12-.5)*.34; zz=2.23+.10*(1-(xx/.17)**2)
        p.co=(x+xx,-1.65,zz,1)
    ob=bpy.data.objects.new(name+' smile',cu); bpy.context.collection.objects.link(ob); apply(ob,black)
    # Hair cap + curls / messy tufts
    uv(name+' hair cap',(x,-1.14,2.82),(.64,.5,.38),hair)
    for i in range(13):
        a=i*2*pi/13
        if kind=='cana':
            uv(name+' curl',(x+cos(a)*.52,-1.2+sin(a)*.25,2.68+random.uniform(-.12,.22)),(.19,.18,.22),hairlight if i%3==0 else hair)
        else:
            uv(name+' hair tuft',(x+cos(a)*.45,-1.18+sin(a)*.18,2.88+random.uniform(-.03,.24)),(.24,.17,.28),hairlight if i%3==0 else hair)
    # headphone band and ear cups
    torus(name+' headphone arch',(x,-1.18,2.88),.68,.075,accent,(pi/2,0,0))
    for side in (-1,1):
        uv(name+' headphone cup',(x+side*.61,-1.23,2.45),(.22,.22,.34),accent)
        uv(name+' headphone inner',(x+side*.63,-1.43,2.45),(.12,.035,.2),gold if kind=='cana' else cyan)
    # accent bow for Cana
    if kind=='cana':
        uv('Cana yellow bow left',(x-.48,-1.17,3.22),(.27,.12,.16),yellow)
        uv('Cana yellow bow right',(x-.18,-1.17,3.22),(.27,.12,.16),yellow)
        uv('Cana bow knot',(x-.33,-1.31,3.22),(.1,.08,.1),gold)
        # jacket lapels and snowflake buttons
        for side in (-1,1):
            cube('Cana yellow jacket trim',(x+side*.38,-1.67,1.48),(.09,.04,.62),yellow,.02)
        # banana emblem
        uv('Cana banana emblem',(x,-1.69,1.08),(.18,.035,.3),gold)
    else:
        # blue hoodie edging and banana emblem
        for side in (-1,1):
            cube('Buasmis blue hoodie piping',(x+side*.4,-1.68,1.42),(.08,.04,.7),blue,.025)
        uv('Buasmis banana emblem',(x,-1.69,1.1),(.18,.035,.3),gold)
    # arms held in gentle open yoga pose; animated shoulder/elbow/hand
    arms=[]
    for side in (-1,1):
        shoulder=(x+side*.48,-1.22,1.65); elbow=(x+side*.9,-1.2,1.55); hand=(x+side*1.18,-1.16,1.72)
        arm=cone_between(name+' sleeve upper',shoulder,elbow,.19,.15,maincolor)
        fore=cone_between(name+' sleeve forearm',elbow,hand,.15,.11,maincolor)
        palm=uv(name+' hand',hand,(.17,.12,.09),skin)
        arms.append((arm,fore,palm,shoulder,elbow,hand,side))
    return arms
cana_arms=host('Cana',-2.35,yellow,yellow,'cana')
buas_arms=host('Buasmis',2.35,blue,blue,'buas')

# SproutBot farmer mascot, small robot between hosts
uv('SproutBot body',(0,-.75,1.18),(.5,.36,.58),white)
cube('SproutBot face screen',(0,-1.09,1.48),(.78,.12,.47),screen,.13)
# cyan digital eyes and smile
for x in (-.16,.16): uv('SproutBot glowing eye',(x,-1.17,1.56),(.065,.035,.09),cyan)
torus('SproutBot smile',(0,-1.17,1.37),.14,.025,cyan,(pi/2,0,0))
uv('SproutBot left arm',(-.57,-.8,1.25),(.16,.18,.38),white)
uv('SproutBot right arm',(.57,-.8,1.25),(.16,.18,.38),white)
uv('SproutBot left foot',(-.25,-.65,.62),(.22,.28,.15),white)
uv('SproutBot right foot',(.25,-.65,.62),(.22,.28,.15),white)
# red Santa hat + striped scarf
cone_between('SproutBot Santa hat',(0,-.8,1.86),(0,-.8,2.48),.37,.02,red)
uv('Santa hat pom',(0,-.8,2.5),(.1,.1,.1),white)
torus('SproutBot scarf',(0,-.77,1.02),.39,.12,red)
cube('SproutBot green scarf stripe',(0,-.89,.98),(.72,.12,.1),scarfgreen,.04)
# tiny farmer leaf badge
uv('SproutBot leaf badge',(.28,-1.2,1.12),(.1,.035,.17),green)

# Scene title sign in foreground
cube('Episode title plaque',(0,-4.45,2.5),(6.9,.2,1.15),darkblue,.16)
text_obj('OUTSIDE YOGA',(0,-4.58,2.68),.55,lightmat)
text_obj('BANANA TREE CHRISTMAS RADIO  â€¢  EPISODE 1',(0,-4.58,2.28),.19,cream)

# lighting
bpy.ops.object.light_add(type='AREA', location=(0,-6,10)); key=bpy.context.object; key.name='Soft moon key'; key.data.energy=1800; key.data.shape='DISK'; key.data.size=8
key.rotation_euler=(math.radians(22),0,0)
bpy.ops.object.light_add(type='AREA', location=(-6,-1,5)); fill=bpy.context.object; fill.name='Warm fire fill'; fill.data.energy=650; fill.data.color=(1,.42,.12); fill.data.size=5; fill.rotation_euler=(math.radians(45),0,math.radians(-35))
bpy.ops.object.light_add(type='AREA', location=(6,3,7)); rim=bpy.context.object; rim.name='Blue city rim'; rim.data.energy=1100; rim.data.color=(.18,.35,1); rim.data.size=5; rim.rotation_euler=(math.radians(25),0,math.radians(145))

# camera and render
bpy.ops.object.camera_add(location=(0,-15,5.7)); cam=bpy.context.object; cam.name='PodTopia establishing camera'
target=Vector((0,-.1,2.2)); cam.rotation_euler=(target- cam.location).to_track_quat('-Z','Y').to_euler(); cam.data.lens=43; bpy.context.scene.camera=cam
scene=bpy.context.scene; scene.render.engine='BLENDER_EEVEE'
scene.eevee.taa_render_samples=32
scene.render.resolution_x=1280; scene.render.resolution_y=720; scene.render.resolution_percentage=100
scene.render.fps=24; scene.frame_start=1; scene.frame_end=192
scene.render.image_settings.file_format='PNG'; scene.render.image_settings.color_mode='RGBA'
scene.view_settings.view_transform='AgX'
scene.render.filepath='C:/Users/dntan/Downloads/BananaTree_Episode1_Working/preview/frame_'
# animate slow camera push and arms
for f,loc in [(1,(0,-15,5.7)),(192,(0,-13.8,5.25))]:
    cam.location=loc; cam.keyframe_insert(data_path='location',frame=f)
for arms in (cana_arms,buas_arms):
    for arm,fore,palm,shoulder,elbow,hand,side in arms:
        for f,offset in [(1,0),(48,.18),(96,0),(144,-.12),(192,0)]:
            arm.rotation_euler[1]=offset*side; arm.keyframe_insert(data_path='rotation_euler',frame=f)
            fore.rotation_euler[1]=-offset*side*.6; fore.keyframe_insert(data_path='rotation_euler',frame=f)
scene.render.image_settings.file_format='FFMPEG'
scene.render.ffmpeg.format='MPEG4'; scene.render.ffmpeg.codec='H264'; scene.render.ffmpeg.constant_rate_factor='MEDIUM'; scene.render.ffmpeg.ffmpeg_preset='GOOD'
scene.render.filepath='C:/Users/dntan/Downloads/BananaTree_Episode1_Working/PodTopia_OutsideYoga_3D_preview.mp4'
scene.render.image_settings.color_mode='RGB'
scene.camera.data.dof.use_dof=True; scene.camera.data.dof.focus_object=None; scene.camera.data.dof.aperture_fstop=8
bpy.ops.wm.save_as_mainfile(filepath='C:/Users/dntan/Downloads/BananaTree_Episode1_Working/PodTopia_OutsideYoga_3D_preview.blend')
bpy.ops.render.render(animation=True)

