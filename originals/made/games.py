"""Five simple models for games and rides: an open cart that fits Alice's rails, a big coin, a big key, and a door with
its frame.

blender -b --factory-startup --python-exit-code 1 --python games.py -- <output folder> [name,name]
In metres, facing -Y (+Z in the glTF). The door and its frame both have their origin on the hinge, on the ground, so
they fit when they're put in the same place, and turning the door left opens it away from its front. Nothing else is used: CC0.
"""
import bpy, sys, math
from mathutils import Vector
OUT, ONLY = (sys.argv[sys.argv.index("--") + 1:] + [""])[:2]
pi = math.pi; M = {}
GOLD, RED, WOOD, DARK, CREAM = "f3b72e", "d1402f", "a8713f", "3a3f47", "f6ead0"

def mat(c, ro, e):
    if (c, ro, e) not in M:
        m = bpy.data.materials.new(c); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
        rgb = [int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)]; lin = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in rgb]
        b.inputs["Base Color"].default_value = (*lin, 1); b.inputs["Roughness"].default_value = ro
        if e: b.inputs["Emission Color"].default_value = (*lin, 1); b.inputs["Emission Strength"].default_value = e
        M[c, ro, e] = m
    return M[c, ro, e]
def fin(c, bev=0, ro=.7, e=0, seg=2):
    o = bpy.context.object; o.data.materials.clear(); o.data.materials.append(mat(c, ro, e))
    if bev:
        bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        m = o.modifiers.new("b", "BEVEL"); m.width = bev; m.segments = seg; m.limit_method = "ANGLE"; bpy.ops.object.modifier_apply(modifier="b")
    bpy.ops.object.shade_smooth_by_angle(angle=.7); return o
def box(x, y, z, w, d, h, c, bev=.01, rot=(0, 0, 0), **k):  # z is the bottom
    bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2), rotation=rot); bpy.context.object.scale = (w, d, h); return fin(c, min(bev, w / 3, d / 3, h / 3), **k)
def rod(a, b, r, c, n=10, r2=None, bev=0, **k):
    a, b = Vector(a), Vector(b); d = b - a
    bpy.ops.mesh.primitive_cone_add(vertices=n, radius1=r, radius2=r if r2 is None else r2, depth=d.length, location=(a + b) / 2, rotation=d.to_track_quat("Z", "Y").to_euler()); return fin(c, bev, **k)
def ring(at, R, r, c, axis="Y", n=32, m=10, **k):
    bpy.ops.mesh.primitive_torus_add(major_segments=n, minor_segments=m, major_radius=R, minor_radius=r, location=at, rotation={"X": (0, pi / 2, 0), "Y": (pi / 2, 0, 0), "Z": (0, 0, 0)}[axis]); return fin(c, **k)
def ball(at, r, c, s=(1, 1, 1), n=14, **k):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=n, ring_count=n * 5 // 8, radius=r, location=at); bpy.context.object.scale = s; return fin(c, **k)
def slab(pts, thick, c, bev=.008, **k):  # a flat shape with a thickness, both ways from its plane
    me = bpy.data.meshes.new("p"); me.from_pydata(pts, [], [list(range(len(pts)))]); o = bpy.data.objects.new("p", me); bpy.context.collection.objects.link(o)
    bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
    m = o.modifiers.new("s", "SOLIDIFY"); m.thickness = thick; m.offset = 0; bpy.ops.object.modifier_apply(modifier="s")
    bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.select_all(action="SELECT"); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode="OBJECT")
    return fin(c, bev, **k)
def star(cx, cz, y, R, thick, c, axis="Y", **k):
    p = []
    for i in range(10): a = pi / 2 + i * pi / 5; r = R if i % 2 == 0 else R * .45; p.append((cx + r * math.cos(a), y, cz + r * math.sin(a)) if axis == "Y" else (y, cx + r * math.cos(a), cz + r * math.sin(a)))
    return slab(p, thick, c, .006, **k)

def big_coin():
    R = .3
    rod((0, -.035, R), (0, .035, R), R - .02, "e39f1d", 40, ro=.45)
    rod((0, -.045, R), (0, .045, R), R, GOLD, 40, bev=.012, ro=.35)
    for s in (-1, 1): ring((0, s * .042, R), R - .045, .018, "ffd257", ro=.35, n=40, m=8); star(0, R - .006, s * .047, .165, .03, "ffd257", ro=.35)

def big_key():
    K = dict(ro=.35)
    ring((0, 0, .45), .105, .034, GOLD, n=28, **K)
    ball((0, 0, .585), .04, "ffd257", **K)
    for s in (-1, 1): ball((s * .135, 0, .45), .04, "ffd257", **K)
    rod((0, 0, .005), (0, 0, .35), .03, GOLD, 14, bev=.006, **K)
    for z, r in ((.335, .05), (.29, .043)): rod((0, 0, z - .014), (0, 0, z + .014), r, "ffd257", 16, bev=.006, **K)
    for z, w in ((.02, .12), (.105, .09)): box(.02 + w / 2, 0, z, w, .04, .05, GOLD, .008, **K)

def door_frame():
    F = "f4ecdc"; W, H, J, D = .92, 2.07, .1, .16
    for x in (-J / 2, W + J / 2): box(x, 0, 0, J, D, H + .005, F, .012); box(x, 0, 0, J + .03, D + .03, .16, F, .01)
    box(W / 2, 0, H, W + 2 * J, D, J, F, .012); box(W / 2, 0, H + J - .01, W + 2 * J + .08, D + .06, .045, F, .012)

def door():
    C, P, G = "2c7d86", "256a72", .025; W, H, T = .92 - 2 * G + .015, 2.045, .045; x0 = G
    box(x0 + W / 2, 0, 0, W, T, H, C, .006)
    for s in (-1, 1):
        for z, h in ((.2, .72), (1.05, .8)):
            for i in (0, 1):
                w = .3; x = x0 + W * (.27 if i == 0 else .73)
                box(x, s * T / 2, z, w, .02, h, P, .008); box(x, s * (T / 2 + .004), z + .045, w - .09, .02, h - .09, C, .008)
        k = x0 + W - .065
        rod((k, s * T / 2, 1.0), (k, s * (T / 2 + .012), 1.0), .035, GOLD, 18, ro=.35); rod((k, s * T / 2, 1.0), (k, s * (T / 2 + .045), 1.0), .013, GOLD, 10, ro=.35); ball((k, s * (T / 2 + .06), 1.0), .032, GOLD, ro=.35)
        rod((k, s * T / 2, .9), (k, s * (T / 2 + .006), .9), .014, DARK, 12)
    for z in (.25, 1.0, 1.8): rod((.012, 0, z), (.012, 0, z + .1), .011, GOLD, 10, ro=.35)

def open_cart():
    # Its wheels run where Alice's cars' do: 0.96 to 1.07 m from the middle.
    X = .88
    side = [(-1.0, .42), (-1.0, 1.04), (-.93, 1.1), (-.78, 1.08), (-.45, .97), (.0, .95), (.13, 1.05), (.26, 1.36), (.35, 1.44), (.48, 1.42), (.98, .9), (1.0, .82), (1.0, .42)]
    for s in (-1, 1):
        slab([(s * X, y, z) for y, z in side], .05, RED, .01)
        for a, b in zip(side[1:-1], side[2:-1]): rod((s * X, *a), (s * X, *b), .03, GOLD, 8, ro=.4); ball((s * X, *b), .03, GOLD, n=6, ro=.4)
        ball((s * X, *side[1]), .03, GOLD, n=8, ro=.4)
        star(-.62, .72, s * (X + .032), .15, .02, GOLD, "X", ro=.4)
        box(s * (X + .03), .12, .5, .015, .95, .05, GOLD, .005, ro=.4)
        for y in (-.62, .62):
            rod((s * .96, y, .3), (s * 1.07, y, .3), .3, DARK, 20, bev=.012)
            rod((s * 1.05, y, .3), (s * 1.075, y, .3), .235, CREAM, 20)
            for i in range(4): a = i * pi / 4; c, q = math.cos(a) * .24, math.sin(a) * .24; rod((s * 1.072, y - c, .3 - q), (s * 1.072, y + c, .3 + q), .018, RED, 6)
            rod((s * .9, y, .3), (s * 1.1, y, .3), .055, GOLD, 12, ro=.4)
    for y in (-.62, .62): rod((-.96, y, .3), (.96, y, .3), .035, DARK, 10)
    for x in (-.5, .5): box(x, 0, .33, .1, 1.9, .1, DARK)
    box(0, 0, .42, 2 * X, 1.98, .06, WOOD, .01)
    for x in range(-4, 5): box(x * .19, -.62, .475, .175, .72, .015, "bb8450" if x % 2 else WOOD, 0)
    box(0, -.985, .42, 2 * X, .05, .64, RED, .01); rod((-X, -.985, 1.07), (X, -.985, 1.07), .035, GOLD, 10, ro=.4)
    # The bench: its top is in the middle of the cart, where somebody sits.
    box(0, .0, .48, 2 * X - .05, .5, .33, "8f2a20", .01); box(0, -.01, .81, 2 * X - .07, .56, .12, CREAM, .035)
    box(0, .265, .86, 2 * X - .07, .1, .56, CREAM, .035, (-.2, 0, 0))
    back = [(.26, 1.36), (.35, 1.44), (.48, 1.42), (.98, .9), (1.0, .82), (1.0, .42)]
    for (y, z), (y2, z2) in zip(back, back[1:]): slab([(-X, y, z), (X, y, z), (X, y2, z2), (-X, y2, z2)], .04, RED, 0)
    rod((-X, .35, 1.44), (X, .35, 1.44), .03, GOLD, 10, ro=.4)
    for y in (-1, 1): rod((0, y * 1.0, .38), (0, y * 1.16, .38), .04, DARK, 10); ring((0, y * 1.2, .38), .055, .02, DARK, "Z", 14, 6)
    for x in (-.52, .52): rod((x, -1.0, .78), (x, -1.06, .78), .11, GOLD, 16, ro=.4); ball((x, -1.055, .78), .085, "fff3b8", (1, .35, 1), ro=.3, e=.6)
    star(0, .77, -1.015, .17, .02, GOLD, ro=.4)

for f in (open_cart, big_coin, big_key, door, door_frame):
    name = f.__name__.replace("_", "-")
    if ONLY and name not in ONLY.split(","): continue
    bpy.ops.wm.read_factory_settings(use_empty=True); M.clear(); f()
    bpy.ops.object.select_all(action="SELECT"); bpy.context.view_layer.objects.active = bpy.data.objects[0]; bpy.ops.object.join(); o = bpy.context.object
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True); o.name = o.data.name = name
    p = [v.co for v in o.data.vertices]; print("MADE", name, "triangles", sum(len(q.vertices) - 2 for q in o.data.polygons), "from", [round(min(v[i] for v in p), 3) for i in range(3)], "to", [round(max(v[i] for v in p), 3) for i in range(3)])
    bpy.ops.export_scene.gltf(filepath=f"{OUT}/{name}.glb", export_format="GLB", export_texcoords=False)
