"""Makes Backstage's own simple models, headless, in Blender (a GPL build tool, never part of the app).

    blender -b --factory-startup --python-exit-code 1 -P make.py -- <downloads folder> <Poly Haven folder> <output folder> [name,name]

Each function is one model, in metres, facing -Y (+Z in the glTF). `<downloads folder>` holds the
models some are made with, each in its own folder (see README.md).
"""
import bpy,sys,math,random,glob
from mathutils import Vector,Matrix
H,PH,OUT,ONLY=(sys.argv[sys.argv.index("--")+1:]+[""])[:4]
pi=math.pi; M={}

def mat(c,ro=.8,a=1,e=0):
    k=(c,ro,a,e)
    if k not in M:
        m=bpy.data.materials.new("c"+c); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]
        rgb=[(int(c[i:i+2],16)/255) for i in(0,2,4)]; lin=[x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in rgb]
        b.inputs["Base Color"].default_value=(*lin,1); b.inputs["Roughness"].default_value=ro; b.inputs["Metallic"].default_value=0
        if a<1: b.inputs["Alpha"].default_value=a; m.surface_render_method="BLENDED"
        if e: b.inputs["Emission Color"].default_value=(*lin,1); b.inputs["Emission Strength"].default_value=e
        M[k]=m
    return M[k]

def fin(c,bev=0,smooth=False,**k):
    o=bpy.context.object; o.data.materials.clear(); o.data.materials.append(mat(c,**k))
    if bev:
        bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
        m=o.modifiers.new("b","BEVEL"); m.width=bev; m.segments=2; m.limit_method="ANGLE"
    if smooth: bpy.ops.object.shade_smooth()
    return o

def box(x,y,z,w,d,h,c,bev=.01,rot=(0,0,0),**k):  # z is the bottom
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z+h/2),rotation=rot); bpy.context.object.scale=(w,d,h); return fin(c,min(bev,w/3,d/3,h/3),**k)

def cyl(x,y,z,r,h,c,n=20,r2=None,rot=(0,0,0),smooth=True,**k):
    bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=h,location=(x,y,z+h/2),rotation=rot); o=fin(c,**k)
    if smooth: bpy.ops.object.shade_smooth_by_angle(angle=.7)
    return o

def rod(a,b,r,c,n=8,r2=None,**k):
    a,b=Vector(a),Vector(b); d=b-a; bpy.ops.mesh.primitive_cone_add(vertices=n,radius1=r,radius2=r if r2 is None else r2,depth=d.length,location=(a+b)/2,rotation=d.to_track_quat("Z","Y").to_euler()); o=fin(c,**k); bpy.ops.object.shade_smooth_by_angle(angle=.7); return o

def ball(x,y,z,r,c,sub=2,s=(1,1,1),smooth=True,noise=0,**k):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=sub,radius=r,location=(x,y,z)); o=bpy.context.object; o.scale=s
    if noise:
        for v in o.data.vertices: v.co*=1+random.uniform(-noise,noise)
    return fin(c,smooth=smooth,**k)

def poly(pts,c,thick=0,**k):
    me=bpy.data.meshes.new("p"); me.from_pydata(pts,[],[list(range(len(pts)))]); o=bpy.data.objects.new("p",me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True)
    if thick: m=o.modifiers.new("s","SOLIDIFY"); m.thickness=thick; m.offset=0
    return fin(c,**k)

def load(f):
    old=set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=f); return [o for o in bpy.data.objects if o not in old]

def bake(objs):  # flat list of meshes in world space
    r=[]; dg=bpy.context.evaluated_depsgraph_get(); objs=[o for o in objs if o.name in bpy.data.objects]
    for o in objs:
        if o.type=="MESH" and any(m.type=="ARMATURE" for m in o.modifiers): o["ev"]=1
    ev={o.name:bpy.data.meshes.new_from_object(o.evaluated_get(dg)) for o in objs if o.type=="MESH" and "ev" in o}
    for o in objs:
        if o.name in ev: o.modifiers.clear(); o.data=ev[o.name]
    for o in list(objs):
        if o.type=="MESH" and o.name.startswith("Icosphere") and not o.data.materials: objs.remove(o); bpy.data.objects.remove(o)
    for o in objs:
        if o.type!="MESH": continue
        w=o.matrix_world.copy(); o.parent=None; o.matrix_world=w; r.append(o)
    for o in objs:
        if o.type!="MESH": bpy.data.objects.remove(o)
    return r

def bounds(objs):
    bpy.context.view_layer.update(); p=[o.matrix_world@v.co for o in objs for v in o.data.vertices]
    return Vector([min(q[i] for q in p) for i in range(3)]),Vector([max(q[i] for q in p) for i in range(3)])

def place(objs,h=None,w=None,at=(0,0,0),turn=0):
    lo,hi=bounds(objs); s=h/(hi.z-lo.z) if h else w/(hi.x-lo.x) if w else 1; c=(lo+hi)/2
    T=Matrix.Translation(at)@Matrix.Rotation(turn,4,"Z")@Matrix.Scale(s,4)@Matrix.Translation((-c.x,-c.y,-lo.z))
    for o in objs: o.matrix_world=T@o.matrix_world
    bpy.context.view_layer.update(); return objs

def dup(objs):
    r=[]
    for o in objs: n=o.copy(); n.data=o.data; bpy.context.collection.objects.link(n); r.append(n)
    return r

K=H+"/kenney-furniture-kit/unpacked/Models/GLTF format/"; W="c69c6d"; DW="8a5a3a"; ST="d9d4c8"; MET="9aa5ad"

K=H+"/kenney-furniture-kit/unpacked/Models/GLTF format/"; W="c69c6d"; DW="8a5a3a"; ST="d9d4c8"; MET="9aa5ad"

K=H+"/kenney-furniture-kit/unpacked/Models/GLTF format/"; W="c69c6d"; DW="8a5a3a"; ST="d9d4c8"; MET="9aa5ad"

K=H+"/kenney-furniture-kit/unpacked/Models/GLTF format/"; W="c69c6d"; DW="8a5a3a"; ST="d9d4c8"; MET="9aa5ad"

K=H+"/kenney-furniture-kit/unpacked/Models/GLTF format/"; W="c69c6d"; DW="8a5a3a"; ST="d9d4c8"; MET="9aa5ad"

def fireplace():
    B="a9573f"; box(0,-.1,0,1.7,.75,.08,"8d8a86"); 
    for s in(-1,1): box(s*.62,.05,.08,.34,.42,1.0,B)
    box(0,.05,.86,.92,.42,.22,B); box(0,.22,.08,.92,.08,.8,"2b2624",0); box(0,-.03,1.08,1.78,.56,.09,DW,.02)
    box(0,.12,1.17,1.1,.3,1.15,B)
    for r in range(4):
        for i in range(-2,3): 
            if abs(i)<2 or r%2==0: box(i*.21+(.1 if r%2 else 0),-.035,1.27+r*.26,.17,.01,.09,"bd6b50",.004)
    for s in(-1,1):
        for r in range(4): box(s*.62,-.165,.2+r*.22,.24,.012,.1,"bd6b50",.004)
    for x in(-.24,0,.24): rod((x,-.05,.1),(x,.15,.1),.012,"33363a"); 
    for a,b in(((-.3,.0,.17),(.3,.1,.17)),((-.28,.12,.17),(.28,.0,.18)),((-.2,.05,.27),(.22,.07,.29))): rod(a,b,.055,"6b4329",10)
    for x,y,h,c in((-.12,.05,.3,"ff8a1f"),(.1,.07,.34,"ff8a1f"),(0,.02,.42,"ffb52e"),(.02,0,.24,"ffe27a")): ball(x,y,.3+h/3,.09,c,2,(1,.6,h/.16),e=1.2)

def sweets(n,c0,rx,ry,h,r=.035):
    for i in range(n): a=random.uniform(0,2*pi); q=math.sqrt(random.random()); ball(c0[0]+rx*q*math.cos(a),c0[1]+ry*q*math.sin(a),c0[2]+random.uniform(0,h),r,random.choice(["e94f64","ffc93c","4fc1e9","7ed957","b57edc","ff8c42"]),1)

def sweet_machine():
    P="e8618c"; Y="ffd45e"; T="45b7b0"
    box(-.45,0,.12,1.3,.8,1.05,P,.05); box(-.45,0,1.17,1.4,.9,.08,Y,.03)
    for x in(-.95,.05): 
        for y in(-.3,.3): cyl(x,y,0,.06,.12,"4a4e57")
    cyl(-.72,0,1.25,.14,.4,T,24,.34); o=cyl(-.72,0,1.65,.36,.42,"cfeaf5",24,a=.35,ro=.2); cyl(-.72,0,2.07,.38,.05,Y,24); ball(-.72,0,2.15,.06,P); sweets(48,(-.72,0,1.6),.26,.26,.36,.05)
    cyl(-.1,.1,1.25,.17,.5,MET,20); ball(-.1,.1,1.75,.17,MET); rod((-.1,.1,1.8),(-.1,.1,2.1),.05,T); rod((-.1,.1,2.1),(-.45,.1,2.1),.05,T); ball(-.1,.1,2.1,.055,T)
    cyl(-.72,-.415,.72,.17,.03,"ffffff",24,rot=(pi/2,0,0)); rod((-.72,-.44,.735),(-.63,-.44,.84),.012,"e94f64")
    for i,c in enumerate(["e94f64","7ed957","ffc93c"]): cyl(-.35+i*.15,-.41,.86,.045,.04,c,14,rot=(pi/2,0,0))
    box(-.2,-.41,.5,.5,.03,.2,"33363a",.01); rod((-.05,-.42,.36),(.12,-.5,.36),.015,MET); ball(.12,-.5,.36,.035,"e94f64")
    box(.75,0,.62,1.2,.5,.07,"33363a",.03)
    for x in(.35,1.2):
        for y in(-.2,.2): box(x,y,0,.06,.06,.62,Y)
    for y in(-.27,.27): box(.77,y,.6,1.25,.04,.13,T)
    for x in(.17,1.35): cyl(x,0,.62,.05,.5,MET,14,rot=(pi/2,0,0))
    box(.24,0,.72,.1,.42,.3,P,.03)
    for i in range(6):
        c=["e94f64","ffc93c","4fc1e9","7ed957","b57edc","ff8c42"][i]; x=.42+i*.16; y=.08*(-1)**i; ball(x,y,.74,.055,c,2,(1,1,.85))
        for s in(-1,1): rod((x+s*.045,y,.74),(x+s*.1,y,.74),.012,c,8,.04)

def hot_tub():
    n=28
    for i in range(n): a=2*pi*i/n; box(1.0*math.cos(a),1.0*math.sin(a),0,.06,.215,.9,"b57a4a" if i%2 else "a86d40",.012,(0,0,a))
    for z in(.16,.66): bpy.ops.mesh.primitive_torus_add(major_radius=1.035,minor_radius=.018,major_segments=40,minor_segments=6,location=(0,0,z)); fin("55585e",smooth=True)
    cyl(0,0,.05,.98,.68,"7cd0ea",32,ro=.2); bpy.ops.mesh.primitive_torus_add(major_radius=1.0,minor_radius=.06,major_segments=36,minor_segments=8,location=(0,0,.9)); fin("8a5a3a",smooth=True)
    random.seed(3)
    for i in range(26): a=random.uniform(0,2*pi); q=.8*math.sqrt(random.random()); ball(q*math.cos(a),q*math.sin(a),.735,random.uniform(.03,.07),"ffffff",1,(1,1,.5))
    box(0,-1.32,0,.75,.32,.5,"a86d40"); box(0,-1.6,0,.75,.3,.25,"b57a4a")

def remote():
    box(0,0,0,.05,.19,.018,"2f333a",.006); cyl(.014,.078,.017,.006,.004,"e94f64",14); cyl(0,.042,.017,.017,.004,"596070",20); cyl(0,.042,.02,.007,.003,"c9ced6",14)
    for r in range(4):
        for i in(-1,0,1): cyl(i*.014,.008-r*.016,.017,.0052,.003,"c9ced6",12)
    for i,c in enumerate(["e94f64","7ed957","ffc93c","4fc1e9"]): box(-.018+i*.012,-.062,.017,.008,.006,.003,c,.001)

def hanger(x,z):
    rod((x,0,z),(x,0,z-.07),.004,MET); rod((x,0,z-.07),(x,-.2,z-.15),.006,W); rod((x,0,z-.07),(x,.2,z-.15),.006,W)

def clothes_rail():
    for x in(-.7,.7): rod((x,0,.08),(x,0,1.6),.018,MET,12); rod((x,-.25,.08),(x,.25,.08),.018,MET,12); [cyl(x,y,0,.035,.05,"33363a",14) for y in(-.24,.24)]
    rod((-.7,0,1.6),(.7,0,1.6),.018,MET,12); rod((-.7,0,.2),(.7,0,.2),.014,MET,12)
    for i,(c,L,sl) in enumerate([("e94f64",.7,1),("4f86c6",.62,1),("ffc93c",1.0,0),("f4f1ea",.66,1),("5b9e6f",.95,0),("7a5ba6",.7,1),("e08a4f",.6,1),("40485c",.8,1)]):
        x=-.52+i*.15; hanger(x,1.6); t=1.46; w=.23 if sl else .27
        prof=[(-.07,t),(-.21,t-.06),(-.19 if sl else -.17,t-.3),(-w,t-L),(w,t-L),(.19 if sl else .17,t-.3),(.21,t-.06),(.07,t)]
        poly([(x,y,z) for y,z in prof],c,.055)
        if sl: [rod((x,s*.19,t-.08),(x,s*.25,t-.52),.045,c,10,.035) for s in(-1,1)]

def lab_bench():
    box(0,0,.82,1.9,.75,.06,"3a4048"); 
    for x in(-.62,0,.62): box(x,0,.08,.6,.68,.74,"eef1f3"); [box(x+s*.145,-.35,.12,.28,.02,.66,"cfe0e8") for s in(-1,1)]; [box(x+s*.03,-.37,.45,.015,.02,.14,MET,.004) for s in(-1,1)]
    box(0,.03,0,1.8,.6,.08,"3a4048"); box(0,.3,.88,1.8,.12,.03,W); [box(x,.3,.88,.04,.12,.42,W) for x in(-.88,.88)]; box(0,.3,1.28,1.8,.16,.03,W)
    G="d8f0f7"
    for i,c in enumerate(["e94f64","4fc1e9","7ed957","ffc93c","b57edc","ff8c42"]): cyl(-.6+i*.07,-.05,.92,.02,.09,c,12); cyl(-.6+i*.07,-.05,.91,.024,.17,G,12,a=.35,ro=.15)
    box(-.425,-.05,.88,.46,.09,.02,W); box(-.425,-.05,.99,.46,.09,.015,W)
    cyl(.02,-.02,.885,.085,.08,"4fc1e9",20,.055); cyl(.02,-.02,.882,.09,.14,G,20,.025,a=.35,ro=.15); cyl(.02,-.02,1.02,.025,.08,G,16,a=.35,ro=.15)
    ball(.24,.02,.965,.08,G,3,a=.35,ro=.15); ball(.24,.02,.95,.066,"7ed957",3); cyl(.24,.02,1.03,.022,.1,G,16,a=.35,ro=.15)
    for i,c in enumerate(["b57edc","ffc93c","e94f64","4fc1e9","7ed957"]): cyl(-.7+i*.17,.3,1.31,.045,.13,c,16); cyl(-.7+i*.17,.3,1.44,.028,.04,"33363a",14)
    m=bake(load(PH+"/industrial_microscope/industrial_microscope.gltf")); place(m,h=.42,at=(.62,-.05,.88))

def palette():
    pts=[]; n=36
    for i in range(n):
        a=2*pi*i/n; r=.2+.03*math.cos(2*a)-(.07*math.exp(-((a-4.4)/.28)**2)); pts.append((r*math.cos(a)*1.15,r*math.sin(a),.008))
    poly(pts,W,.014); cyl(.1,-.09,.0,.024,.018,"33261c",18)
    for i,c in enumerate(["e94f64","ff8c42","ffc93c","7ed957","4fc1e9","4f5fc6","b57edc","ffffff"]): a=.15+i*.42; ball(.165*math.cos(a)*1.12,.15*math.sin(a),.018,.024,c,2,(1,1,.45))

def canvas():
    box(0,0,0,.6,.022,.8,W,.004); box(0,-.006,-.004,.612,.03,.808,"fbfaf5",.006); box(0,.006,.04,.53,.03,.72,W,.002); box(0,.012,.06,.49,.03,.68,"efeadd",.001)

def brush():
    rod((0,0,.0),(0,0,.19),.0035,"c8553d",12,.006); rod((0,0,.19),(0,0,.225),.006,MET,12,.0065); ball(0,0,.243,.0075,"4f86c6",2,(1,1,2.8))

def rubbish():
    b=bake(load(PH+"/trashbag/trashbag.gltf"))
    for i,(x,y,z,h,t) in enumerate([(-.42,0,0,.62,.4),(.15,.18,0,.66,2),(.55,-.1,0,.52,4),(.0,-.38,0,.5,5),(.08,.05,.42,.5,1)]): place(dup(b),h=h,at=(x,y,z),turn=t)
    for o in b: bpy.data.objects.remove(o)
    place(bake(load(K+"cardboardBoxOpen.glb")),h=.34,at=(-.75,-.35,0),turn=.4); [cyl(x,y,0,.035,.12,c,14) for x,y,c in((.5,-.55,"e94f64"),(-.3,-.62,"4fc1e9"))]

def shower_bath():
    m=place(bake(load(K+"bathtub.glb")),h=.62); lo,hi=bounds(m)
    x=hi.x-.06; rod((x,hi.y-.04,.6),(x,hi.y-.04,2.05),.014,MET); rod((x,hi.y-.04,2.05),(x-.3,0,2.05),.012,MET); cyl(x-.3,0,1.99,.09,.03,MET,20)
    rod((lo.x,lo.y+.03,2.0),(hi.x,lo.y+.03,2.0),.012,MET); n=22; w=(hi.x-lo.x)*.5
    me=bpy.data.meshes.new("c"); v=[]; f=[]
    for i in range(n+1): a=lo.x+.05+w*i/n; y=lo.y+.03+.03*math.sin(i*1.9); v+=[(a,y,.35),(a,y,1.98)]
    for i in range(n): f.append((2*i,2*i+2,2*i+3,2*i+1))
    me.from_pydata(v,[],f); o=bpy.data.objects.new("c",me); bpy.context.collection.objects.link(o); me.materials.append(mat("8ed0dc")); mo=o.modifiers.new("s","SOLIDIFY"); mo.thickness=.012

def lily_pads():
    b=bake(load(H+"/low-poly-lily-pad/unpacked/scene.gltf")); random.seed(4)
    for x,y,w,t in((0,0,.6,0),(.55,.2,.45,2),(-.5,.25,.5,4),(.3,-.45,.42,1),(-.35,-.4,.36,5),(.05,.6,.4,3)): place(dup(b),w=w,at=(x,y,random.uniform(0,.006)),turn=t)
    for o in b: bpy.data.objects.remove(o)
    for ring,(n,L,up,c) in enumerate(((9,.13,.45,"f7b7cf"),(8,.12,.85,"fbd3e0"),(5,.09,1.2,"fff0f5"))):
        for i in range(n):
            a=2*pi*(i+.5*ring)/n; d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0)); C=Vector((.08,-.05,.02)); e=d*math.cos(up)+Vector((0,0,math.sin(up))); poly([C,C+e*L*.5-s*.035,C+e*L,C+e*L*.5+s*.035],c,.006)
    ball(.08,-.05,.05,.025,"ffd45e")

def helicopter(): m=bake(load(H+"/helicopter/helicopter.glb")); place(m,h=3.2,turn=pi)

def cot():
    for x in(-.62,.62):
        for y in(-.33,.33): box(x,y,0,.06,.06,1.0,W,.012); ball(x,y,1.02,.04,W)
    for y in(-.33,.33): box(0,y,.88,1.2,.04,.06,W); box(0,y,.3,1.2,.04,.06,W); [cyl(-.52+i*.104,y,.35,.012,.54,"e9d3ae",10) for i in range(11)]
    for x in(-.62,.62): box(x,0,.3,.035,.62,.62,"e9d3ae",.02); box(x,0,.9,.045,.62,.06,W)
    box(0,0,.33,1.2,.62,.05,W); box(0,0,.38,1.16,.6,.12,"fdfdfb",.04); box(.2,0,.45,.74,.61,.07,"8ec5e8",.03); box(-.43,0,.49,.22,.42,.07,"ffffff",.03)

def drawers():
    box(0,0,.1,1.0,.48,.75,W,.012); box(0,0,.85,1.06,.53,.04,DW,.012); [box(x,y,0,.06,.06,.1,DW) for x in(-.44,.44) for y in(-.18,.18)]
    for r in range(3):
        for s in(-1,1): box(s*.245,-.245,.13+r*.24,.46,.02,.21,"d9b284",.008); ball(s*.245,-.268,.235+r*.24,.018,DW)

CK=H+"/kenney-car-kit/unpacked/Models/GLB format/"

def car(n,h): m=bake(load(CK+n+".glb")); return place(m,h=h)

def recolour(m,test,c,**k):  # faces whose picture colour passes the test
    for o in m:
        me=o.data; img=next(n.image for n in me.materials[0].node_tree.nodes if n.type=="TEX_IMAGE"); w,h=img.size; px=img.pixels[:] if not hasattr(recolour,"px") else recolour.px; recolour.px=px
        uv=me.uv_layers.active.data; me.materials.append(mat(c,**k)); seen={}
        for p in me.polygons:
            u=sum(uv[i].uv[0] for i in p.loop_indices)/p.loop_total; v=sum(uv[i].uv[1] for i in p.loop_indices)/p.loop_total
            i=4*(min(h-1,int(v%1*h))*w+min(w-1,int(u%1*w))); c3=tuple(round(q,2) for q in px[i:i+3]); seen[c3]=seen.get(c3,0)+1
            if test(*c3): p.material_index=len(me.materials)-1
        print("COL",o.name,sorted(seen.items(),key=lambda t:-t[1])[:9])

def limousine():
    m=car("sedan",1.45); lo,hi=bounds(m); L=3.2
    recolour(m,lambda r,g,b:r>.8 and .345<g<.62 and b<.45,"23262d",ro=.35)
    for o in m:
        I=o.matrix_world.inverted(); me=o.data=o.data.copy()
        if "wheel" in o.name:
            c=sum((o.matrix_world@v.co for v in me.vertices),Vector())/len(me.vertices); sh=L/2 if c.y>0 else -L/2
            for v in me.vertices: q=o.matrix_world@v.co; q.y+=sh; v.co=I@q
        else:
            for v in me.vertices: q=o.matrix_world@v.co; q.y+=L/2 if q.y>0.02 else -L/2; v.co=I@q
    for i in range(3):
        for s in(-1,1): box(s*.52,-1.35+i*1.3,.88,.06,.1,.36,"23262d",.01,(0,-s*.22,0))

PX=.735

def sedan(): car("sedan",1.5)

def hatchback(): car("hatchback-sports",1.4)

def flat_truck(): car("truck-flat",1.9)

def off_road_large(): car("suv-luxury",1.85)

def van(): car("van",2.1)

def taxi(): car("taxi",1.6)

def police_car():
    m=car("police",1.6); lo,hi=bounds(m); body=[o for o in m if "wheel" not in o.name]; w=hi.x-lo.x
    recolour(body,lambda r,g,b:r>.75 and g<.4 and b<.45,"2f6fe0",ro=.3); recolour(body,lambda r,g,b:r<.5 and .3<g<.5 and .4<b<.56,"f3f5f7",ro=.4)
    print("POL",lo,hi)
    for s in(-1,1):
        for r in range(2):
            for i in range(6): box(s*PX,-.52+i*.21,.62+r*.13,.03,.208,.128,"f7e01c" if (i+r)%2 else "1f4fb8",0)

def ambulance(): car("ambulance",2.5)

def fire_engine(): car("firetruck",3)

def lorry(): car("delivery",3)

def sailing_boat(): m=bake(load(glob.glob(H+"/sailboat/*.glb")[0])); place(m,h=6,turn=pi/2)

def computer():
    place(bake(load(K+"computerScreen.glb")),h=.42,at=(0,.12,0)); place(bake(load(K+"computerKeyboard.glb")),w=.42,at=(0,-.16,0)); place(bake(load(K+"computerMouse.glb")),w=.06,at=(.3,-.16,0))

def double_bed(): place(bake(load(K+"bedDouble.glb")),w=1.6)

def park_bench():
    for x in(-.7,.7): box(x,-.18,0,.06,.06,.42,"3c4a45"); box(x,.2,0,.06,.06,.42,"3c4a45"); box(x,0,.38,.06,.5,.05,"3c4a45"); rod((x,.2,.4),(x,.31,.9),.028,"3c4a45"); box(x,-.02,.6,.06,.46,.04,"3c4a45"); box(x,-.22,.42,.05,.05,.19,"3c4a45")
    for y in(-.2,-.07,.06): box(0,y,.43,1.6,.11,.035,"a86d40")
    for i in range(3): box(0,.195+i*.035,.5+i*.145,1.6,.03,.11,"a86d40",rot=(-.21,0,0))

def pot(r=.17,h=.26,c="c96f45"): cyl(0,0,0,r*.72,h,c,24,r); cyl(0,0,h-.05,r*1.1,.07,c,24,r*1.12); cyl(0,0,h+.012,r*1.0,.012,"4a3426",24)

def sunflower():
    pot(); m=bake(load(H+"/sunflower-low-poly/unpacked/scene.gltf")); place(m,h=.95,at=(0,0,.26))

def volleyball():
    bpy.ops.mesh.primitive_cube_add(size=2); o=bpy.context.object; m=o.modifiers.new("s","SUBSURF"); m.subdivision_type="SIMPLE"; m.levels=m.render_levels=4; bpy.ops.object.modifier_apply(modifier="s"); me=o.data
    for c in("f6f3e8","f2c230","2f62b5"): me.materials.append(mat(c,.6))
    for p in me.polygons:
        n=max(range(3),key=lambda i:abs(p.normal[i])); t=p.center[(n+1)%3]; p.material_index=0 if abs(t)<.36 else (1 if t>0 else 2)
    for v in me.vertices: v.co=v.co.normalized()*.105
    for p in me.polygons: p.use_smooth=True
    o.location=(0,0,.105)

def trunk(h,r,c,lean=.1,seg=5):
    p=[Vector((lean*math.sin(i*1.3),lean*.6*math.sin(i*.9+1),h*i/seg)) for i in range(seg+1)]; p[0]=Vector((0,0,0))
    for i in range(seg): rod(p[i],p[i+1],r*(1-.45*i/seg),c,10,r*(1-.45*(i+1)/seg)); ball(*p[i+1],r*(1-.45*(i+1)/seg)*1.01,c,2)
    cyl(0,0,0,r*1.6,r*1.4,c,10,r*.95); return p[-1]

def willow():
    B="7b5b3e"; t=trunk(3.6,.38,B,.18); G=["7fa63f","8fb64c","6d9436","9cc05a"]
    ends=[]
    for i in range(9): a=2*pi*i/9+.2; e=t+Vector((1.7*math.cos(a),1.7*math.sin(a),1.3+.35*(i%3))); rod(t-Vector((0,0,.15)),e,.15,B,8,.07); ends.append(e)
    top=t+Vector((0,0,2.2)); rod(t,top,.2,B,8,.08)
    for e in ends: ball(e.x,e.y,e.z+.25,.95,random.choice(G),2,(1.1,1.1,.6),False,.09)
    ball(top.x,top.y,top.z+.1,1.5,G[1],2,(1.2,1.2,.6),False,.09)
    for ring,(R,n) in enumerate(((3.15,46),(2.5,34),(1.75,20))):
        for i in range(n):
            a=2*pi*(i+random.uniform(-.3,.3))/n; r=R*random.uniform(.9,1.06); z0=6.0-.36*(R-1.5)*1.1+random.uniform(-.15,.2); L=z0-random.uniform(.55,1.7); sway=random.uniform(.05,.22)
            pt=[Vector((math.cos(a)*(r-.55),math.sin(a)*(r-.55),z0+.18)),Vector((math.cos(a)*r,math.sin(a)*r,z0-.35)),Vector((math.cos(a)*(r+sway),math.sin(a)*(r+sway),z0-L*.6)),Vector((math.cos(a)*(r+sway*.6),math.sin(a)*(r+sway*.6),z0-L))]
            g=random.choice(G); rod(pt[0],pt[1],.13,g,5,.17); rod(pt[1],pt[2],.17,g,5,.13); rod(pt[2],pt[3],.13,g,5,.02)

def blobs(L,G,noise=.08,sub=2): [ball(x,y,z,r,random.choice(G),sub,(1,1,sz),False,noise) for x,y,z,r,sz in L]

def fig():
    B="a59a88"; G=["4f8a3c","5c9a45","437a34"]; t=trunk(1.1,.24,B,.08,3); L=[]
    for i in range(6): a=2*pi*i/6; e=t+Vector((1.35*math.cos(a),1.35*math.sin(a),.75+.25*(i%2))); rod(t-Vector((0,0,.1)),e,.12,B,8,.06); L.append((e.x,e.y,e.z+.35,.95,.75))
    L.append((0,0,2.75,1.35,.7)); blobs(L,G,.1); random.seed(5)
    for x,y,z,r,s in L[:6]:
        for k in range(4): a=math.atan2(y,x)+random.uniform(-1,1); u=random.uniform(-.5,.2); q=math.sqrt(1-u*u); X,Y,Z=x+r*q*math.cos(a),y+r*q*math.sin(a),z+r*s*u; ball(X,Y,Z,.085,"5b3a6b",2,(1,1,1.25)); 

def bay():
    B="6e5a48"; G=["2f5d38","376a40","295231"]; trunk(1.0,.13,B,.02,2); blobs([(0,0,1.75,.95,1.05),(.15,.05,2.6,.85,1),(-.08,.05,3.4,.68,1.05),(0,0,4.05,.42,1.3),(-.35,-.2,2.1,.75,1),(.35,.25,2.0,.72,1),(.1,-.35,2.7,.6,1)],G,.07)

def hibiscus():
    G=["3f7d3b","4a8b45","357034"]; L=[(0,0,.55,.55,.95),(.4,.1,.45,.42,1),(-.4,.05,.46,.44,1),(.05,-.35,.42,.42,.95),(0,.35,.45,.42,1),(.1,0,.95,.4,.85)]; blobs(L,G,.09); random.seed(8); pts=[]
    while len(pts)<17:
        x,y,z,r,s=random.choice(L); a=random.uniform(0,2*pi); u=random.uniform(-.1,.95); q=math.sqrt(1-u*u); d=Vector((q*math.cos(a),q*math.sin(a),u)); p=Vector((x,y,z))+Vector((d.x*r,d.y*r,d.z*r*s))
        if any((p-Vector(l[:3])).length<l[3]*.9 for l in L if l[:3]!=(x,y,z)) or any((p-w).length<.2 for w in pts): continue
        pts.append(p); R=d.to_track_quat("Z","Y").to_matrix()
        for k in range(5):
            b=2*pi*k/5; P=[(0,0,.01),(.07*math.cos(b-.5),.07*math.sin(b-.5),.03),(.125*math.cos(b-.25),.125*math.sin(b-.25),.05),(.125*math.cos(b+.25),.125*math.sin(b+.25),.05),(.07*math.cos(b+.5),.07*math.sin(b+.5),.03)]
            poly([p+R@Vector(v) for v in P],"e2345a",.008)
        rod(p,p+d*.13,.009,"ffd45e",6); ball(*(p+d*.13),.016,"ffd45e",1)

def agave():
    random.seed(2)
    for ring,(n,L,up) in enumerate(((11,.75,.35),(10,.72,.75),(8,.62,1.1),(5,.5,1.4))):
        for i in range(n):
            a=2*pi*(i+ring*.5)/n; d=Vector((math.cos(a),math.sin(a),0)); s=Vector((-math.sin(a),math.cos(a),0)); Z=Vector((0,0,1)); v=[]; f=[]
            for k,(t,w,b) in enumerate(((0,.05,0),(.3,.085,-.02),(.65,.07,-.02),(.92,.02,.0))):
                an=up-.35*t; c=d*(L*t*math.cos(an)+.04)+Z*(L*t*math.sin(an)+.03); up2=Z*math.cos(an)-d*math.sin(an); v+=[c-s*w+up2*.03,c-up2*.02,c+s*w+up2*.03]
            for k in range(3): q=3*k; f+=[(q,q+1,q+4,q+3),(q+1,q+2,q+5,q+4),(q,q+3,q+5,q+2)]
            an=up-.35; tip=d*(L*math.cos(an)+.04)+Z*(L*math.sin(an)+.03); v.append(tip); f+=[(9,10,12),(10,11,12),(11,9,12)]
            me=bpy.data.meshes.new("l"); me.from_pydata(v,[],f); o=bpy.data.objects.new("l",me); bpy.context.collection.objects.link(o); me.materials.append(mat(["6f9f93","7bab9d","88b5a6"][i%3])); rod(tip-(tip-d*.04).normalized()*.02,tip+(tip-d*.04).normalized()*.03,.006,"5a3b2a",5,.001)

def maple():
    m=bake(load(H+"/simple-japanese-tree/unpacked/scene.gltf"))
    for o in m:
        for s in o.data.materials:
            b=s.node_tree.nodes.get("Principled BSDF"); c=b.inputs["Base Color"].default_value
            if c[0]>c[1]*1.3 and c[2]>c[1]: b.inputs["Base Color"].default_value=(.47,.025,.018,1)
    place(m,h=4)

def birch():
    B="ece8df"; h=4.6; p=[Vector((.09*math.sin(i*1.1),.06*math.sin(i*.8+1),h*i/8)) for i in range(9)]; p[0]=Vector((0,0,0)); R=lambda i:.15*(1-.75*i/8)
    for i in range(8):
        rod(p[i],p[i+1],R(i),B,12,R(i+1))
        for k in range(3): a=random.uniform(0,2*pi); f=random.random(); c=p[i].lerp(p[i+1],f); r=R(i)*(1-f)+R(i+1)*f; box(c.x+math.cos(a)*r*.93,c.y+math.sin(a)*r*.93,c.z,.03,random.uniform(.06,.14)*(1-i/12),random.uniform(.03,.06),"3b3733",.004,(0,0,a))
    G=["9dbb4a","8bab3d","aec95e"]; L=[]
    for i in range(16):
        q=i/15; a=i*2.4; z=1.9+3.1*q; r=(1.15-.75*q)*random.uniform(.85,1.1); b=p[min(8,int(z/h*8))]; e=Vector((b.x+r*math.cos(a),b.y+r*math.sin(a),z+.35)); rod(b+Vector((0,0,-.1)),e,.03,B,6,.012); L.append((e.x,e.y,e.z,.62-.18*q,1.15))
    L.append((p[8].x,p[8].y,5.2,.5,1.5)); blobs(L,G,.13)

def suitcase():
    C="9b5a34"; D="5e3521"; box(0,0,.02,.7,.2,.46,C,.03); box(0,0,.235,.706,.206,.012,D,.002)
    for x in(-.2,.2): box(x,0,.015,.05,.212,.47,D,.004); box(x,-.108,.3,.034,.012,.045,"d8b155",.004)
    for x in(-.34,.34):
        for y in(-.09,.09):
            for z in(.0,.44): box(x,y,z+.02,.05,.045,.05,D,.012)
    for x in(-.075,.075): box(x,0,.475,.025,.03,.035,"d8b155",.004)
    rod((-.075,0,.505),(-.05,0,.54),.012,D); rod((-.05,0,.54),(.05,0,.54),.012,D); rod((.05,0,.54),(.075,0,.505),.012,D)

def thistle_patch():
    b=bake(load(H+"/thistle/unpacked/scene.gltf"))
    for x,y,h,a in((0,0,1.05,0),(.42,.18,.9,1.3),(-.4,.12,.95,2.4),(.18,-.36,.8,3.6),(-.24,-.34,.85,5)): place(dup(b),h=h,at=(x,y,0),turn=a)
    for o in b: bpy.data.objects.remove(o)

def joshua():
    m=bake(load(H+"/joshua-trees-free-low-poly/unpacked/scene.gltf"))
    for o in list(m):
        if any(k in o.name for k in("Object_8","Object_4","Object_6")): m.remove(o); bpy.data.objects.remove(o)
    for o in list(m):  # the middle one of the three trees, by its separate pieces
        if "Object_10" in o.name: m.remove(o); bpy.data.objects.remove(o); continue
        n=len(o.data.vertices); par=list(range(n))
        def f(i):
            while par[i]!=i: par[i]=par[par[i]]; i=par[i]
            return i
        for e in o.data.edges: par[f(e.vertices[0])]=f(e.vertices[1])
        y={}
        for v in o.data.vertices: y.setdefault(f(v.index),[]).append((o.matrix_world@v.co).y)
        keep={k for k,L in y.items() if -25<sum(L)/len(L)<18}; import bmesh
        bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); bmesh.ops.delete(bm,geom=[v for v in bm.verts if f(v.index) not in keep],context="VERTS"); bm.to_mesh(o.data); bm.free()
    place(m,h=6)

def lathe(prof,c,n=24,**k):  # a profile of (radius, height), turned about the middle
    v=[(r*math.cos(2*pi*i/n),r*math.sin(2*pi*i/n),z) for r,z in prof for i in range(n)]; f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    f+=[tuple(range(n))[::-1],tuple(range((len(prof)-1)*n,len(prof)*n))]
    me=bpy.data.meshes.new("l"); me.from_pydata(v,[],f); o=bpy.data.objects.new("l",me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True)
    fin(c,**k); bpy.ops.object.shade_smooth_by_angle(angle=.7); return o

def water_bottle():  # plain, with no label: clear plastic over water, and a blue cap; as tall as Alice's cola bottle, which it replaces
    side=[(.0345,.012)]+[(r,z) for i in range(5) for r,z in((.0345,.034+i*.022),(.0322,.0385+i*.022),(.0345,.043+i*.022))]
    out=[(.022,.0015),(.030,.0),(.0335,.004)]+side+[(.0345,.150),(.0318,.168),(.0235,.190),(.0145,.206),(.0125,.211),(.0125,.220)]
    full=[(r-.0016,z+(.002 if z<.01 else 0)) for r,z in out if z<=.168]
    lathe(full,"9fd6ee",ro=.15); lathe(out,"e6f6fc",a=.32,ro=.08)
    lathe([(.0152,.2125),(.0152,.2155)],"2f7fc4"); lathe([(.0150,.2165),(.0156,.2175),(.0156,.2360),(.0140,.2400)],"2f7fc4",30)

def dolls_house():  # the walls, floors and roof stay whole; the small parts are thinned to fit the budget
    import bmesh
    m=bake(load(H+"/dollhouse/unpacked/scene.gltf")); small=[]; kept=0
    for o in m:
        bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4)
        if o.data.materials[0].name.split(".")[0] in("Walls","Floor","Roof","None"): kept+=sum(len(f.verts)-2 for f in bm.faces); bm.to_mesh(o.data); bm.free(); continue
        bmesh.ops.dissolve_limit(bm,angle_limit=math.radians(28),verts=bm.verts,edges=bm.edges,delimit={"MATERIAL"}); bmesh.ops.triangulate(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); small.append(o)
    n=sum(len(o.data.polygons) for o in small); print("kept",kept,"small",n)
    for o in small: d=o.modifiers.new("d","DECIMATE"); d.ratio=min(1,(17500-kept)/n)
    place(m,h=.9,turn=-pi/2)

ALL = [fireplace, sweet_machine, hot_tub, remote, clothes_rail, lab_bench, palette, canvas, brush, rubbish, shower_bath, lily_pads, helicopter, limousine, sedan, hatchback, flat_truck, off_road_large, van, taxi, police_car, ambulance, fire_engine, lorry, sailing_boat, computer, double_bed, park_bench, cot, drawers, sunflower, volleyball, willow, fig, bay, hibiscus, agave, maple, birch, suitcase, thistle_patch, joshua, water_bottle, dolls_house]
for fn in ALL:
    if ONLY and fn.__name__ not in ONLY.split(","): continue
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); random.seed(7)
    try: fn()
    except Exception as e: import traceback; traceback.print_exc(); print("FAILED",fn.__name__); continue
    bpy.context.view_layer.update(); ms=[o for o in bpy.data.objects if o.type=="MESH"]; bpy.ops.object.select_all(action="DESELECT")
    for o in ms: o.data=o.data.copy() if o.data.users>1 else o.data; o.select_set(True)
    bpy.context.view_layer.objects.active=ms[0]; bpy.ops.object.convert(target="MESH"); bpy.ops.object.join(); o=bpy.context.object; bpy.ops.object.transform_apply(); lo,hi=bounds([o]); o.data.transform(Matrix.Translation((-(lo.x+hi.x)/2,-(lo.y+hi.y)/2,-lo.z))); o.name=o.data.name=fn.__name__
    bpy.ops.export_scene.gltf(filepath=f"{OUT}/{fn.__name__}.glb",export_format="GLB"); print("MADE",fn.__name__,"tris",sum(len(p.vertices)-2 for p in o.data.polygons),[round(x,2) for x in hi-lo],"mats",len(o.data.materials))
