# Gives a child Rhys's shirt and jeans, fitted by their skeletons, in another colour.
import bpy,os,sys,colorsys,numpy as np
from mathutils import Vector
kid,out,hue=sys.argv[sys.argv.index('--')+1:]; M=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../../models/makehuman/Biped/')
bpy.ops.wm.read_factory_settings(use_empty=True)
def load(p):
    old=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=M+p+'.glb'); new=[o for o in bpy.data.objects if o not in old]
    for o in list(new):
        if o.name.startswith('Icosphere'): new.remove(o); bpy.data.objects.remove(o)
    return next(o for o in new if o.type=='ARMATURE'),[o for o in new if o.type=='MESH']
A,K=load(kid)
if kid!='p05':
    B,R=load('p05'); suit=next(o for o in R if 'suit' in o.name)
    J=lambda a:{b.name:np.array(a.matrix_world@b.head_local) for b in a.data.bones}
    a,b=J(A),J(B); use=[n for n in b if n in a and n!='Root' and not any(w in n for w in('index','middle','ring','pinky','thumb','eye','jaw','tongue'))]
    top=lambda ms:max((o.matrix_world@Vector(c)).z for o in ms if o.name.endswith('.body') for c in o.bound_box); s=top(K)/top(R)
    P,Q=[],[]
    for n in use:
        for d in ((0,0,0),(0,.12,0),(0,-.12,0),(.12,0,0),(-.12,0,0)): P.append(b[n]+d); Q.append(a[n]+np.array(d)*s*1.03)
    P,Q=np.array(P),np.array(Q); n=len(P); G=np.linalg.norm(P[:,None]-P[None],axis=-1)+np.eye(n)*1e-3; T=np.c_[np.ones(n),P]
    L=np.block([[G,T],[T.T,np.zeros((4,4))]]); W=np.linalg.lstsq(L,np.r_[Q,np.zeros((4,3))],rcond=None)[0]
    mw=np.array(suit.matrix_world); V=np.array([v.co for v in suit.data.vertices])@mw[:3,:3].T+mw[:3,3]
    N=np.linalg.norm(V[:,None]-P[None],axis=-1)@W[:n]+np.c_[np.ones(len(V)),V]@W[n:]
    cl=next(o for o in K if 'suit' in o.name); K.remove(cl); bpy.data.objects.remove(cl)
    iv=np.array(A.matrix_world.inverted()); N=N@iv[:3,:3].T+iv[:3,3]
    suit.parent=A; suit.matrix_parent_inverse.identity(); suit.matrix_basis.identity(); suit.data.vertices.foreach_set('co',N.ravel())
    for m in suit.modifiers:
        if m.type=='ARMATURE': m.object=A
    suit.name=suit.data.name=kid+'.male_casualsuit03'
    for o in R:
        if o!=suit: bpy.data.objects.remove(o)
    bpy.data.objects.remove(B); K.append(suit); bpy.context.view_layer.update()
    # The skin the new clothes hide: legs above the shoes, and arms above the wrists.
    body=next(o for o in K if o.name.endswith('.body')); import bmesh; bm=bmesh.new(); bm.from_mesh(body.data); w=body.matrix_world; hand=a['hand_l']; elbow=a['lowerarm_l']; low=a['upperarm_l'][2]
    axis=(hand-elbow)/np.linalg.norm(hand-elbow)
    def hide(f):
        c=np.array(w@f.calc_center_median()); m=np.array([abs(c[0]),c[1],c[2]])
        return (c[2]<a['pelvis'][2] and abs(c[0])<abs(a['thigh_l'][0])*2.2 and c[2]>a['foot_l'][2]+.02) and abs(c[0])<abs(elbow[0])*.9 or (abs(c[0])>abs(a['upperarm_l'][0])*.95 and c[2]<low+.1 and (m-np.array([abs(hand[0]),hand[1],hand[2]]))@np.array([abs(axis[0]),axis[1],axis[2]])<-.025*s)
    bmesh.ops.delete(bm,geom=[f for f in bm.faces if hide(f)],context='FACES'); bm.to_mesh(body.data); bm.free()
suit=next(o for o in K if 'suit' in o.name)
if hue!='-':
    for n in suit.data.materials[0].node_tree.nodes:
        if n.type=='TEX_IMAGE' and n.image:
            im=n.image; x=np.array(im.pixels[:]).reshape(-1,4); r,g,bl=x[:,0],x[:,1],x[:,2]; mx=x[:,:3].max(1); mn=x[:,:3].min(1); warm=(r>=mx-1e-6)&(mx-mn>.04)&(r>bl)
            if warm.mean()<.05: continue
            t=np.array(colorsys.hsv_to_rgb(float(hue.split(',')[0]),float(hue.split(',')[1]),1)); v=mx[warm]*float(hue.split(',')[2]); x[warm,:3]=np.clip(v[:,None]*t,0,1); im.pixels.foreach_set(x.astype(np.float32).ravel()); im.update(); im.pack(); print('KID recoloured',im.name,round(float(warm.mean()),2))
bpy.ops.export_scene.gltf(filepath=out,export_format='GLB',export_image_format='AUTO'); print('KID OUT',out)
