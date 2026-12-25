# Dresses one of Backstage's people as a pirate: shells cut from their own body and clothes keep the skeleton's weights.
import bpy,sys,math,bmesh
from mathutils import Vector
src,out,shirt,trs=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
for o in list(bpy.data.objects):
    if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
arm=next(o for o in bpy.data.objects if o.type=="ARMATURE"); P=arm.name; F=1.78/max((o.matrix_world@v.co).z for o in bpy.data.objects if o.type=="MESH" and o.name==P+".body" for v in o.data.vertices); arm.scale=arm.scale*F; bpy.context.view_layer.update(); body=bpy.data.objects[P+".body"]; ms=[o for o in bpy.data.objects if o.type=="MESH"]
for o in list(ms):
    if "glasses" in o.name: ms.remove(o); bpy.data.objects.remove(o)
cl=next(o for o in ms if "suit" in o.name); shoes=next(o for o in ms if "shoes" in o.name)
def J(b): return arm.matrix_world@arm.data.bones[b].head_local
def bb(o):
    q=[o.matrix_world@v.co for v in o.data.vertices]; return Vector([min(p[i] for p in q) for i in range(3)]),Vector([max(p[i] for p in q) for i in range(3)])
blo,bhi=bb(body); H=bhi.z; neck=J("neck_01"); head=J("head"); eyeO=next(o for o in ms if "low-poly" in o.name); elo,ehi=bb(eyeO); ez=(elo.z+ehi.z)/2
print("DIM",P,H,"neck",neck,"head",head,"eyes",elo,ehi,"knee",J("calf_l"),"pelvis",J("pelvis"),"ankle",J("foot_l"),[b.name for b in arm.data.bones if "arm" in b.name or "hand" in b.name][:6],"clothes",bb(cl))
def mat(n,c,r=.85):
    m=bpy.data.materials.new(P+"."+n); m.use_nodes=True; b=m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value=(*[((x/255)/12.92 if x/255<=.04045 else ((x/255+.055)/1.055)**2.4) for x in c],1); b.inputs["Roughness"].default_value=r; b.inputs["Metallic"].default_value=0; return m
RED=mat("bandana",(178,34,45)); SASH=mat("sash",(150,28,38)); COAT=mat("waistcoat",(74,50,38)); BLACK=mat("black",(28,26,26),.5); GOLD=mat("gold",(222,176,62),.35)
def shell(o,name,keep,d,m,thick=.004,smooth=2,shape=None,cuts=()):
    n=o.copy(); n.data=o.data.copy(); n.name=n.data.name=P+"."+name; bpy.context.collection.objects.link(n); M=n.matrix_world; I=M.inverted()
    bm=bmesh.new(); bm.from_mesh(n.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5)
    for co,no in cuts: bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-6,plane_co=I@Vector(co),plane_no=(M.to_3x3().transposed()@Vector(no)).normalized())
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if not keep(M@f.calc_center_median())],context="FACES"); bmesh.ops.delete(bm,geom=[v for v in bm.verts if not v.link_faces],context="VERTS"); bm.normal_update()
    for _ in range(smooth): bmesh.ops.smooth_vert(bm,verts=[v for v in bm.verts if not v.is_boundary],factor=.5,use_axis_x=True,use_axis_y=True,use_axis_z=True)
    bm.normal_update(); s=M.to_scale().x
    for v in bm.verts: v.co+=v.normal*(d/s)
    if shape:
        for v in bm.verts: v.co=I@shape(M@v.co)
    bm.to_mesh(n.data); bm.free(); n.data.materials.clear(); n.data.materials.append(m)
    for p in n.data.polygons: p.material_index=0; p.use_smooth=True
    if thick:
        bpy.context.view_layer.objects.active=n; q=n.modifiers.new("s","SOLIDIFY"); q.thickness=thick/s; q.offset=-1; n.modifiers.move(len(n.modifiers)-1,0); bpy.ops.object.modifier_apply(modifier="s")
    print("SHELL",name,len(n.data.polygons)); return n
def rigid(o,bone,m,name):
    o.name=o.data.name=P+"."+name; o.data.materials.clear(); o.data.materials.append(m); bpy.context.view_layer.objects.active=o; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.object.transform_apply(location=True,rotation=True,scale=True); bpy.ops.object.shade_smooth()
    g=o.vertex_groups.new(name=bone); g.add(range(len(o.data.vertices)),1,"REPLACE"); o.parent=arm; o.matrix_parent_inverse=arm.matrix_world.inverted(); q=o.modifiers.new("Armature","ARMATURE"); q.object=arm; return o
k=(H-neck.z)/.27
fy=elo.y  # the front is -Y
cy=head.y; top=H
BN=(0,.16,1); BC=lambda d:(0,fy,ez+.032*k+d)
Z=lambda z:((0,0,z),(0,0,1))
def brow(p): return ez+.032*k-(p.y-fy)*.16   # slopes down to the back
hats=[o for o in ms if any(w in o.name for w in("short","long","bob","braid","afro","ponytail"))]
WHITE=mat("spacesuit",(232,234,238)); GREY=mat("grey",(120,126,134)); STRIPE=mat("stripe",(196,40,44)); BLUE=mat("blue",(40,92,170)); VISOR=mat("visor",(226,170,60),.25); DARK=mat("dark",(52,56,64),.6)
def box(c,size,m,bone,name,bevel=.02):
    bpy.ops.mesh.primitive_cube_add(size=1,location=c); o=bpy.context.object; o.scale=size; bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); q=o.modifiers.new("b","BEVEL"); q.width=bevel; q.segments=3; bpy.ops.object.modifier_apply(modifier="b"); return rigid(o,bone,m,name)
suitlo,suithi=bb(cl); kn=J("calf_l").z; ak=J("foot_l").z; hip=J("thigh_l").z
# The suit: the child's own shirt and trousers, thicker, smoother and white.
suit=shell(cl,"spacesuit",lambda p:True,.02,WHITE,0,6)
def limb(a,b,t0,t1):
    A,B=J(a),J(b); ax=(B-A); L=ax.length; ax=ax/L
    def f(p,side):
        A2=Vector((A.x*side,A.y,A.z)); d=Vector((ax.x*side,ax.y,ax.z)); q=p-A2; t=q.dot(d); return t0*L<t<t1*L and (q-d*t).length<.13
    cuts=[]
    for side in(1,-1):
        A2=Vector((A.x*side,A.y,A.z)); d=Vector((ax.x*side,ax.y,ax.z)); cuts+=[(tuple(A2+d*t*L),tuple(d)) for t in(t0,t1)]
    return (lambda p:f(p,1 if p.x>0 else -1)),cuts
for a,b,t0,t1,n in(("upperarm_l","lowerarm_l",.52,.68,"arm-stripes"),("thigh_l","calf_l",.62,.72,"leg-stripes")):
    f,c=limb(a,b,t0,t1); shell(cl,n,f,.0245,STRIPE,0,4,cuts=c)
shell(cl,"boots",lambda p:p.z<ak+.17,.03,GREY,.004,4,cuts=[Z(ak+.17)]); shoes.data.materials[0]=GREY
h=J("hand_l"); e=J("lowerarm_l"); f,c=limb("lowerarm_l","hand_l",.86,3)
shell(body,"gloves",lambda p:f(p) if abs(p.x)<abs(h.x)+.02 else abs(p.x)>abs(h.x),.005,DARK,0,0,cuts=c[:1]+c[2:3])
f,c=limb("lowerarm_l","hand_l",.72,.9); shell(cl,"cuffs",f,.026,GREY,.004,2,cuts=c)
ch=J("spine_03"); y0=min((cl.matrix_world@v.co).y for v in cl.data.vertices if abs((cl.matrix_world@v.co).z-ch.z)<.06 and abs((cl.matrix_world@v.co).x)<.08); y1=max((cl.matrix_world@v.co).y for v in cl.data.vertices if abs((cl.matrix_world@v.co).z-ch.z)<.1 and abs((cl.matrix_world@v.co).x)<.08)
cz=ch.z-.01
box((0,y0-.045,cz),(.2,.07,.13),WHITE,"spine_03","chest-pack",.015)
for x,z,m,n in((-.055,.025,STRIPE,"a"),(0,.025,BLUE,"b"),(.055,.025,VISOR,"c")): 
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.015,depth=.016,location=(x,y0-.084,cz+z),rotation=(math.pi/2,0,0)); rigid(bpy.context.object,"spine_03",m,"button-"+n)
box((0,y0-.083,cz-.03),(.13,.012,.03),DARK,"spine_03","panel",.004)
box((0,y1+.085,cz+.02),(.32,.15,.44),WHITE,"spine_03","backpack",.035); box((0,y1+.165,cz+.1),(.2,.012,.1),GREY,"spine_03","backpack-panel",.004)
# A fastening down the front, over the gap where the shirt buttons.
q=[suit.matrix_world@v.co for v in suit.data.vertices]; zs=[neck.z+.02-(neck.z+.02-hip-.02)*n/14 for n in range(15)]; ys=[]
for z in zs: ys.append(min((p.y for p in q if abs(p.z-z)<.03 and abs(p.x)<.06),default=y0))
me=bpy.data.meshes.new("zip"); v=[]
for z,y in zip(zs,ys): v+=[(-.028,y+.004,z),(.028,y+.004,z)]
me.from_pydata(v,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(14)]); o=bpy.data.objects.new("zip",me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; m_=o.modifiers.new("s","SOLIDIFY"); m_.thickness=.012; m_.offset=0; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.object.modifier_apply(modifier="s"); rigid(o,"spine_03",GREY,"fastening")
low=[n for n in o.data.vertices if (o.matrix_world@n.co).z<J("spine_02").z]; g=o.vertex_groups.new(name="spine_01"); g.add([n.index for n in low],1,"REPLACE"); o.vertex_groups["spine_03"].remove([n.index for n in low])
belt=shell(cl,"belt",lambda p:hip+.07<p.z<hip+.115 and abs(p.x)<.24,.027,GREY,.004,3,cuts=[Z(hip+.07),Z(hip+.115)])
# The helmet, open at the front so the face shows, with its gold visor pushed up.
R=.172*k; c0=Vector((0,(elo.y+.115*k),ez+.012*k)); TH=math.radians(50)
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=36,radius=R,location=(0,0,0),rotation=(math.pi/2,0,0)); hel=bpy.context.object; bpy.ops.object.transform_apply(location=False,rotation=True,scale=True)
def cap(o,axis,ang,inside):
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],dist=1e-6,plane_co=axis*math.cos(ang)*o.data.vertices[0].co.length,plane_no=axis)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if ((f.calc_center_median().normalized().dot(axis)>math.cos(ang))!=inside)],context="FACES"); bm.to_mesh(o.data); bm.free()
def thick(o,t):
    bpy.context.view_layer.objects.active=o; q=o.modifiers.new("s","SOLIDIFY"); q.thickness=t; q.offset=1; bpy.ops.object.modifier_apply(modifier="s")
front=Vector((0,-1,0)); cap(hel,front,TH,False); cap(hel,Vector((0,0,-1)),math.radians(32),False); thick(hel,.006); hel.location=c0; rigid(hel,"head",WHITE,"helmet")
bpy.ops.mesh.primitive_torus_add(major_radius=R*math.sin(TH),minor_radius=.009*k,major_segments=48,minor_segments=8,location=c0+front*R*math.cos(TH),rotation=(math.pi/2,0,0)); rigid(bpy.context.object,"head",GREY,"helmet-rim")
bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=36,radius=R*1.06,location=(0,0,0)); vis=bpy.context.object; el=math.radians(64); cap(vis,Vector((0,-math.cos(el),math.sin(el))),math.radians(33),True); thick(vis,.004); vis.location=c0; rigid(vis,"head",VISOR,"visor")
bpy.ops.mesh.primitive_torus_add(major_radius=.118*k,minor_radius=.02*k,major_segments=40,minor_segments=10,location=(0,c0.y+.01*k,c0.z-R*.93)); rigid(bpy.context.object,"spine_03",GREY,"neck-ring")
# Hair is tucked in: only what fits inside the helmet, above the ring.
for o in hats:
    bm=bmesh.new(); bm.from_mesh(o.data); w=o.matrix_world
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if (w@f.calc_center_median()-c0).length>R*.985 or (w@f.calc_center_median()).z<c0.z-R*.8],context="FACES"); bm.to_mesh(o.data); bm.free()
bpy.data.objects.remove(cl)
bpy.ops.export_scene.gltf(filepath=out,export_format="GLB",export_image_format="AUTO"); print("OUT",out)
