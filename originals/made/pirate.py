# Dresses one of Backstage's people as a pirate: shells cut from their own body and clothes keep the skeleton's weights.
import bpy,sys,math,bmesh
from mathutils import Vector
src,out,shirt,trs=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=src)
for o in list(bpy.data.objects):
    if o.name.startswith("Icosphere"): bpy.data.objects.remove(o)
arm=next(o for o in bpy.data.objects if o.type=="ARMATURE"); P=arm.name; body=bpy.data.objects[P+".body"]; ms=[o for o in bpy.data.objects if o.type=="MESH"]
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
k=(H-neck.z)/.27  # head size against an adult's
fy=elo.y  # the front is -Y
cy=head.y; top=H
BN=(0,.16,1); BC=lambda d:(0,fy,ez+.032*k+d)
Z=lambda z:((0,0,z),(0,0,1))
def brow(p): return ez+.032*k-(p.y-fy)*.16   # slopes down to the back
hats=[o for o in ms if any(w in o.name for w in("short","long","bob","braid","afro","ponytail"))]
ban=shell(body,"bandana",lambda p:p.z>brow(p) and p.z>neck.z,.011*k,RED,.004,3,cuts=[(BC(0),BN)])
band=shell(body,"bandana-band",lambda p:brow(p)-.002*k<p.z<brow(p)+.024*k and p.z>neck.z,.0155*k,SASH,.004,2,cuts=[(BC(-.002*k),BN),(BC(.024*k),BN)])
bpy.context.view_layer.update(); lo,hi=bb(band); kz=brow(Vector((0,hi.y,0)))+.012*k; ky=hi.y
bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.02*k,location=(0,ky+.006,kz)); rigid(bpy.context.object,"head",RED,"knot")
for s,l in((-1,.15),(1,.12)):
    me=bpy.data.meshes.new("t"); v=[]; f=[]; n=6
    for i in range(n+1):
        t=i/n; c=Vector((s*(.006+.05*t)*k,ky+.008+.03*math.sin(t*2.2)*k,kz-l*k*t)); w=(.008+.017*math.sin(min(1,t*1.4)*pi/2) if False else .007+.018*t)*k; v+=[(c.x-w,c.y,c.z),(c.x+w,c.y+.004*math.sin(t*9),c.z)]
    f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; me.from_pydata(v,[],f); o=bpy.data.objects.new("t",me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.004; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.object.modifier_apply(modifier="s"); rigid(o,"head",RED,"tail"+("a" if s<0 else "b"))
# eye patch: over their left eye, following the face
ex=ehi.x*.62 if ehi.x>0 else .03
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=10,radius=1,location=(ex*1.03,fy-.004*k,ez-.002*k),rotation=(0,0,.3*(1 if ex>0 else -1))); o=bpy.context.object
for v in o.data.vertices: v.co=Vector((v.co.x*(1-.12*max(0,-v.co.z)),v.co.y,v.co.z))
o.scale=(.0265*k,.0085*k,.0235*k); rigid(o,"head",BLACK,"patch")
def strap(p):
    z=ez+.004*k+(p.x-ex)*-.38; return p.z>neck.z and abs(p.z-z)<.0065*k and not((p.x-ex)**2+(p.z-ez)**2<(.017*k)**2)
shell(body,"strap",lambda p:strap(p) and p.z<brow(p)+.01,.0035*k,BLACK,.002,1,cuts=[((ex,0,ez+.004*k+d*.0065*k),(.38,0,1)) for d in(-1,1)])
ear=max((body.matrix_world@v.co for v in body.data.vertices if (body.matrix_world@v.co).z>neck.z+.05*k and abs((body.matrix_world@v.co).z-(ez-.035*k))<.008*k),key=lambda p:-p.x)
bpy.ops.mesh.primitive_torus_add(major_radius=.0095*k,minor_radius=.0017*k,major_segments=20,minor_segments=6,location=(ear.x*.985,ear.y,ear.z-.009*k),rotation=(0,math.pi/2,0)); rigid(bpy.context.object,"head",GOLD,"earring")
# sash, waistcoat, boots from the clothes
pz=J("spine_01").z; w0,w1=pz-.035,pz+.05; arms=lambda p:abs(p.x)>abs(J("upperarm_l").x)*1.0
sash=shell(cl,"sash",lambda p:w0<p.z<w1 and not arms(p),.02,SASH,.004,3,cuts=[Z(w0),Z(w1)])
buck=bb(sash); 
bpy.ops.mesh.primitive_torus_add(major_radius=.024,minor_radius=.005,major_segments=4,minor_segments=6,location=(0,buck[0].y-.004,(w0+w1)/2),rotation=(math.pi/2,math.pi/4,0)); rigid(bpy.context.object,"pelvis",GOLD,"buckle")
def tail(x0,l,w,name):
    me=bpy.data.meshes.new("t"); v=[]; n=6; y=(buck[0].y+buck[1].y)/2
    for i in range(n+1): t=i/n; z=w1-.03-l*t; X=x0+.012*t*(1 if x0>0 else -1); v+=[(X,y-.035-w*.5*(1+.3*t),z),(X+.004,y-.035+w*.5*(1+.3*t),z)]
    me.from_pydata(v,[],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]); o=bpy.data.objects.new("t",me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.006; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.object.modifier_apply(modifier="s"); rigid(o,"pelvis",SASH,name)
tail(buck[0].x-.004,.26,.06,"sash-end")
sh=J("upperarm_l"); 
AX=abs(sh.x)*.98
shell(cl,"waistcoat",lambda p:w0+.02<p.z<neck.z+.01 and (abs(p.x)>.1 or p.z<neck.z-.05) and abs(p.x)<abs(sh.x)*.98 and not(p.y<(buck[0].y+buck[1].y)/2 and abs(p.x)<.045+max(0,(p.z-w1))*.13),.009,COAT,.004,2,cuts=[Z(w0+.02),Z(neck.z-.05),((.1,0,0),(1,0,0)),((-.1,0,0),(1,0,0)),((AX,0,0),(1,0,0)),((-AX,0,0),(1,0,0)),((.045,0,w1),(1,0,-.13)),((-.045,0,w1),(1,0,.13))])
kn=J("calf_l").z; ak=J("foot_l").z
shell(cl,"boots",lambda p:p.z<kn-.07,.012,BLACK,.004,2,cuts=[Z(kn-.07)]); cuff=shell(cl,"boot-cuffs",lambda p:kn-.115<p.z<kn-.055,.02,BLACK,.005,2,cuts=[Z(kn-.115),Z(kn-.055)])
def tint(o,test,rgb,keep=.55):
    for m in o.data.materials:
        for n in m.node_tree.nodes:
            if n.type=="TEX_IMAGE" and n.image and n.outputs[0].links and any(l.to_socket.name=="Base Color" or l.to_node.type in("MIX","MIX_RGB") for l in n.outputs[0].links): pass
sh_m=shoes.data.materials[0]; shoes.data.materials[0]=BLACK
if "hair" in shirt:
    for o in hats: bpy.data.objects.remove(o)
if "beard" in shirt:
    hb=mat("beard",(120,114,108) if "grey" in shirt else (52,36,28)); jaw=ez-.105*k
    shell(body,"beard",lambda p:p.y<head.y+.012*k and neck.z+.03*k<p.z<ez-.052*k+max(0,(p.y-fy)*.45) and not(abs(p.x)<.027*k and ez-.083*k<p.z<ez-.056*k and p.y<fy+.03),.0065*k,hb,.003,1,cuts=[Z(neck.z+.03*k),((0,fy,ez-.052*k),(0,-.45,1)),((.027*k,0,0),(1,0,0)),((-.027*k,0,0),(1,0,0)),Z(ez-.083*k),Z(ez-.056*k),((0,head.y+.012*k,0),(0,1,0))])
bpy.ops.export_scene.gltf(filepath=out,export_format="GLB",export_image_format="AUTO"); print("OUT",out)
