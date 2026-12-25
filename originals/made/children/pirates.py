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
# Each child has something of their own: headscarf or hat, waistcoat, sash, and an extra.
LOOK={"p02":((20,132,128),(120,38,52),(214,120,36),"spyglass"),"p10":((104,52,140),(62,72,58),(222,170,48),"parrot"),"p09":((24,24,28),(28,42,86),(176,30,42),"captain"),"p05":((178,34,45),(74,50,38),(150,28,38),"patch")}[P]; EXTRA=LOOK[3]
RED=mat("bandana",LOOK[0]); SASH=mat("sash",LOOK[2]); COAT=mat("waistcoat",LOOK[1]); BLACK=mat("black",(28,26,26),.5); GOLD=mat("gold",(222,176,62),.35)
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
from math import pi
def surf(f,nu,nv,m,name,bone,closed=True,thick=0):
    me=bpy.data.meshes.new(name); v=[f(a/nu,b/nv) for b in range(nv+1) for a in range(nu+(0 if closed else 1))]; w=nu if closed else nu+1
    me.from_pydata(v,[],[(b*w+a,b*w+(a+1)%w,(b+1)*w+(a+1)%w,(b+1)*w+a) for b in range(nv) for a in range(nu)]); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o)
    if thick:
        bpy.context.view_layer.objects.active=o; q=o.modifiers.new("s","SOLIDIFY"); q.thickness=thick; q.offset=1; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.object.modifier_apply(modifier="s")
    return rigid(o,bone,m,name)
def ball(c,size,m,bone,name,rot=(0,0,0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20,ring_count=12,radius=1,location=c,rotation=rot); o=bpy.context.object; o.scale=size; return rigid(o,bone,m,name)
hz=ez+.062*k
if EXTRA=="captain":
    BONE=mat("bone",(236,230,214)); q=[o.matrix_world@v.co for o in [body]+hats for v in o.data.vertices]; q=[p for p in q if abs(p.z-hz)<.018*k]; x1=max(abs(p.x) for p in q)+.007*k; ya=min(p.y for p in q)-.007*k; yb=max(p.y for p in q)+.007*k; my=(ya+yb)/2; ry=(yb-ya)/2
    def ring(a,grow=0): return Vector((math.sin(a)*(x1+grow),my-math.cos(a)*(ry+grow),0))
    def crown(u,t):
        a=u*2*pi; e=t*pi/2; p=ring(a)*1; return Vector((p.x*math.cos(e)**.55,my+(p.y-my)*math.cos(e)**.55,hz+math.sin(e)*.1*k))
    surf(crown,40,10,RED,"hat-crown","head")
    def brim(a,t,off=0):
        up=abs(math.cos(a))**.8; front=math.cos(a)>0; hh=(.118 if front else .1)*k*up; out=(.03*up+.085*(1-up)**1.3)*k*(t**.8)
        p=ring(a,out+off+.004*k); return Vector((p.x,p.y,hz-.004*k+hh*t+.018*k*(1-up)*t))
    surf(lambda u,t:brim(u*2*pi,t),64,8,RED,"hat-brim","head",thick=.004)
    surf(lambda u,t:brim(u*2*pi,1,.0055*k*math.cos(t*2*pi))+Vector((0,0,.0055*k*math.sin(t*2*pi))),64,8,GOLD,"hat-trim","head")
    # The skull and crossbones, laid on the front of the brim. (u, v) are metres across and up.
    rr=x1*.55+ry*.45
    def on(u,v,lift): return brim(u/rr,.5+v/(.118*k),lift)
    def patch2(pts,m,name,lift):
        me=bpy.data.meshes.new(name); c=Vector((sum(p[0] for p in pts)/len(pts),sum(p[1] for p in pts)/len(pts),0)); n=len(pts); v=[on(c.x,c.y,lift)]
        for f_ in(.5,1): v+=[on(c.x+(p[0]-c.x)*f_,c.y+(p[1]-c.y)*f_,lift) for p in pts]
        F_=[(0,1+a,1+(a+1)%n) for a in range(n)]+[(1+a,1+n+a,1+n+(a+1)%n,1+(a+1)%n) for a in range(n)]
        me.from_pydata(v,[],F_); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); m.use_backface_culling=False; rigid(o,"head",m,name)
    el=lambda cx,cy,a,b,n=24:[(cx+a*math.cos(q*2*pi/n)*k,cy+b*math.sin(q*2*pi/n)*k) for q in range(n)]
    for sgn in(1,-1):
        ang=sgn*.5; L=.04*k; dx,dy=math.cos(ang),math.sin(ang); w=.0055*k; cy=-.012*k; n=8
        pts=[(-dx*L*t_-dy*w*s_,cy-dy*L*t_+dx*w*s_) for t_,s_ in((1,1),(-1,1),(-1,-1),(1,-1))]; patch2([(pts[a][0]+(pts[(a+1)%4][0]-pts[a][0])*b/5,pts[a][1]+(pts[(a+1)%4][1]-pts[a][1])*b/5) for a in range(4) for b in range(5)],BONE,"bone"+("a" if sgn>0 else "b"),.0075*k)
        for e_ in(1,-1):
            for z_ in(1,-1): patch2(el(e_*dx*L-dy*w*z_,cy+e_*dy*L+dx*w*z_,.0075,.0075,12),BONE,f"knob{sgn}{e_}{z_}",.0078*k)
    patch2(el(0,.008*k,.0225,.0205),BONE,"skull",.0095*k); patch2([(-.012*k,-.004*k),(.012*k,-.004*k),(.0115*k,-.022*k),(0,-.024*k),(-.0115*k,-.022*k)],BONE,"jaw",.0093*k)
    INK=mat("ink",(20,18,20))
    for x_ in(-1,1): patch2(el(x_*.0088*k,.005*k,.0058,.0064,14),INK,"socket"+str(x_),.0115*k)
    patch2([(-.0028*k,-.0065*k),(.0028*k,-.0065*k),(0,-.0015*k)],INK,"nose",.0115*k)
    for x_ in(-.005,0,.005): patch2([(x_*k-.0006*k,-.0125*k),(x_*k+.0006*k,-.0125*k),(x_*k+.0006*k,-.0215*k),(x_*k-.0006*k,-.0215*k)],INK,"teeth"+str(x_),.0112*k)
    for o in hats:
        bm=bmesh.new(); bm.from_mesh(o.data); w=o.matrix_world; bmesh.ops.delete(bm,geom=[f for f in bm.faces if (w@f.calc_center_median()).z>hz+.012*k],context="FACES"); bm.to_mesh(o.data); bm.free()
else:
    ban=shell(body,"bandana",lambda p:p.z>brow(p) and p.z>neck.z,.011*k,RED,.004,3,cuts=[(BC(0),BN)])
    band=shell(body,"bandana-band",lambda p:brow(p)-.002*k<p.z<brow(p)+.024*k and p.z>neck.z,.0155*k,SASH,.004,2,cuts=[(BC(-.002*k),BN),(BC(.024*k),BN)])
    bpy.context.view_layer.update(); lo,hi=bb(band); kz=brow(Vector((0,hi.y,0)))+.012*k; ky=hi.y
    bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=8,radius=.02*k,location=(0,ky+.006,kz)); rigid(bpy.context.object,"head",RED,"knot")
    for s,l in((-1,.15),(1,.12)):
        me=bpy.data.meshes.new("t"); v=[]; f=[]; n=6
        for i in range(n+1):
            t=i/n; c=Vector((s*(.006+.05*t)*k,ky+.008+.03*math.sin(t*2.2)*k,kz-l*k*t)); w=(.008+.017*math.sin(min(1,t*1.4)*pi/2) if False else .007+.018*t)*k; v+=[(c.x-w,c.y,c.z),(c.x+w,c.y+.004*math.sin(t*9),c.z)]
        f=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]; me.from_pydata(v,[],f); o=bpy.data.objects.new("t",me); bpy.context.collection.objects.link(o); bpy.context.view_layer.objects.active=o; q=o.modifiers.new("s","SOLIDIFY"); q.thickness=.004; bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.ops.object.modifier_apply(modifier="s"); rigid(o,"head",RED,"tail"+("a" if s<0 else "b"))
if EXTRA=="patch":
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
sh=J("upperarm_l"); tz=J("spine_03")
if EXTRA=="captain":
    yf=lambda x,z:min(p.y for o in bpy.data.objects if o.name==P+".waistcoat" for p in [o.matrix_world@v.co for v in o.data.vertices] if abs(p.x-x)<.03 and abs(p.z-z)<.05)
    for n in range(4):
        for x_ in(-1,1): z=w1+.045+n*.062; x=(.062+max(0,(z-w1))*.13)*x_; ball((x,yf(x,z)-.002,z),(.0095,.006,.0095),GOLD,"spine_02","coat-button%d%d"%(n,x_))
if EXTRA=="spyglass":
    BRASS=mat("brass",(196,150,62),.35); WOOD=mat("wood",(88,52,30),.6)
    from mathutils.bvhtree import BVHTree
    dg=bpy.context.evaluated_depsgraph_get(); worn=[]
    for o in bpy.data.objects:
        if o.type!="MESH" or o in hats: continue
        worn.append((o.matrix_world.copy(),o.matrix_world.inverted(),BVHTree.FromObject(o,dg)))
    def front(x,z):
        ys=[]
        for w,wi,t in worn:
            a=wi@Vector((x,-1,z)); d=(wi.to_3x3()@Vector((0,1,0))).normalized(); hit=t.ray_cast(a,d)[0]
            if hit: ys.append((w@hit).y)
        return min(ys)
    # It lies against the sash, in a loop of it, and leans back on the waistcoat, so it never floats in front of her.
    bz=(w0+w1)/2; bx=buck[0].x*.55; tz_=w1+.1; tx=bx+.45*(tz_-bz); lie=lambda x,z,r:min(front(x+a,z+b) for a in(-r*.5,0,r*.5) for b in(-.01,0,.01))
    low=Vector((bx,lie(bx,bz,.021)-.012,bz)); high=Vector((tx,lie(tx,tz_,.0175)-.0165,tz_)); d=(high-low).normalized(); rot=d.to_track_quat("Z","Y").to_euler(); c=low+d*.075
    bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=.0262,depth=.034,location=low,rotation=rot); rigid(bpy.context.object,"spine_01",SASH,"spyglass-loop")
    for n,(t,l,rad,m) in enumerate(((-.07,.15,.021,WOOD),(.04,.08,.0175,BRASS),(.105,.06,.014,BRASS),(-.147,.012,.0235,BRASS),(.005,.012,.0225,BRASS),(.137,.01,.0165,WOOD))):
        bpy.ops.mesh.primitive_cylinder_add(vertices=20,radius=rad,depth=l,location=c+d*t,rotation=rot); rigid(bpy.context.object,"spine_01",m,"spyglass%d"%n)
    SCARF=mat("neckerchief",(196,40,52)); nk=neck.z+.022; q=[body.matrix_world@v.co for v in body.data.vertices]; q=[p for p in q if abs(p.z-nk)<.012 and abs(p.x)<.085]; nx=max(abs(p.x) for p in q)+.006; n0=min(p.y for p in q)-.006; n1=max(p.y for p in q)+.006
    # The scarf goes round the outside of the collar, high at the back and low at the front.
    N=40; cy=(n0+n1)/2; R_=[]
    for q_ in range(N):
        an=q_/N*2*pi; c_=math.cos(an); z=neck.z+.018-.040*c_; best=0
        for dz in(-.012,-.006,0,.006,.012):
            for w,wi,t in worn:
                D=Vector((math.sin(an),-c_,0)); st=Vector((0,cy,z+dz))+D*.16; hit=t.ray_cast(wi@st,(wi.to_3x3()@-D).normalized(),.16)[0]
                if hit: best=max(best,((w@hit)-Vector((0,cy,z+dz))).dot(D))
        R_.append(min(best,.095))
    for _ in range(3): R_=[(R_[q_-1]+2*R_[q_]+R_[(q_+1)%N])/4 for q_ in range(N)]
    def ringat(u,t):
        an=u*2*pi; rr_=R_[round(u*N)%N]+.004+.007*math.cos(t*2*pi); return Vector((math.sin(an)*rr_,cy-math.cos(an)*rr_,neck.z+.018-.040*math.cos(an)+.016*math.sin(t*2*pi)))
    surf(ringat,N,10,SCARF,"neckerchief","spine_03")
    # The knot sits on the front of it, and the ends lie on the shirt below.
    kz=neck.z-.03; kn0=Vector((0,cy-R_[0]-.012,kz)); ball(kn0,(.017,.014,.017),SCARF,"spine_03","neckerchief-knot")
    for x_ in(-1,1):
        def end(u,t,x_=x_):
            x=x_*(.006+.05*t)+(u-.5)*(.016+.036*t); z=kz-.004-.092*t; lie=min(front(x+a,z+b) for a in(-.006,0,.006) for b in(-.006,0,.006))
            return Vector((x,lie-.0045-.004*(1-t),z))
        surf(end,8,14,SCARF,"neckerchief-end%d"%x_,"spine_03",closed=False,thick=.0025)
if EXTRA=="parrot":
    PR=mat("parrot-red",(206,38,40)); PB=mat("parrot-blue",(30,92,190)); PY=mat("parrot-yellow",(240,190,40)); PW=mat("parrot-white",(244,240,232)); PK=mat("parrot-black",(26,26,30),.5)
    top=max((p for o in bpy.data.objects if o.name in(P+".waistcoat",cl.name) for p in [o.matrix_world@v.co for v in o.data.vertices] if abs(p.x-(abs(sh.x)*1.0+.012))<.02 and abs(p.y-sh.y)<.04),key=lambda p:p.z)
    b=top+Vector((.012,0,-.004)); B="spine_03"
    ball(b+Vector((0,.012,.085)),(.045,.05,.075),PR,B,"parrot-body",(-.35,0,0)); ball(b+Vector((0,-.018,.175)),(.036,.04,.038),PR,B,"parrot-head")
    for x_ in(-1,1):
        ball(b+Vector((x_*.04,.03,.082)),(.012,.034,.066),PB,B,"parrot-wing%d"%x_,(-.45,0,x_*.12)); ball(b+Vector((x_*.044,.014,.112)),(.0115,.028,.03),PY,B,"parrot-wing-top%d"%x_,(-.45,0,x_*.12))
        ball(b+Vector((x_*.026,-.036,.18)),(.013,.017,.016),PW,B,"parrot-cheek%d"%x_); ball(b+Vector((x_*.0375,-.041,.184)),(.0045,.0055,.0055),PK,B,"parrot-eye%d"%x_)
        for f_ in(-1,1): ball(b+Vector((x_*.018+f_*.006,-.012,.004)),(.0055,.018,.006),PK,B,"parrot-toe%d%d"%(x_,f_))
    beak=lambda u,t:b+Vector((math.sin(u*2*pi)*.0165*(1-t)**.7,-.05-.032*math.sin(t*pi*.62)-math.cos(u*2*pi)*.013*(1-t)**.7*(1-t),.178-.034*t**1.7-math.cos(u*2*pi)*-.012*(1-t)**.7*t+.004*math.cos(u*2*pi)*(1-t)))
    surf(beak,14,8,PK,"parrot-beak",B)
    for n,(m,l,x_) in enumerate(((PR,.2,0),(PB,.165,-.013),(PB,.165,.013))): ball(b+Vector((x_,.075+l*.16,.03-l*.33)),(.011,.0065,l*.5),m,B,"parrot-tail%d"%n,(.42,0,0))

def tint(o,test,rgb,keep=.55):
    for m in o.data.materials:
        for n in m.node_tree.nodes:
            if n.type=="TEX_IMAGE" and n.image and n.outputs[0].links and any(l.to_socket.name=="Base Color" or l.to_node.type in("MIX","MIX_RGB") for l in n.outputs[0].links): pass
sh_m=shoes.data.materials[0]; shoes.data.materials[0]=BLACK
# Hair shows below the headscarf, not through it.
for o in (hats if EXTRA!="captain" else []):
    bm=bmesh.new(); bm.from_mesh(o.data); w=o.matrix_world
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if brow(w@f.calc_center_median())-.002*k<(w@f.calc_center_median()).z],context="FACES"); bm.to_mesh(o.data); bm.free()
if "beard" in shirt:
    hb=mat("beard",(120,114,108) if "grey" in shirt else (52,36,28)); jaw=ez-.105*k
    shell(body,"beard",lambda p:p.y<head.y+.012*k and neck.z+.03*k<p.z<ez-.052*k+max(0,(p.y-fy)*.45) and not(abs(p.x)<.027*k and ez-.083*k<p.z<ez-.056*k and p.y<fy+.03),.0065*k,hb,.003,1,cuts=[Z(neck.z+.03*k),((0,fy,ez-.052*k),(0,-.45,1)),((.027*k,0,0),(1,0,0)),((-.027*k,0,0),(1,0,0)),Z(ez-.083*k),Z(ez-.056*k),((0,head.y+.012*k,0),(0,1,0))])
bpy.ops.export_scene.gltf(filepath=out,export_format="GLB",export_image_format="AUTO"); print("OUT",out)
