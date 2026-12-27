"""Two beds, a child's and an adult's, whose covers go over someone lying in them and whose pillow takes their head.

blender -b --factory-startup --python beds.py -- lying.json .
lying.json: where the surface of eight of Backstage's people is once they've lain down, measured on StoryStage's
stage every 2 cm: [x, height, z] in metres.
Blender's -y is the foot of the bed, which is the model's front, so somebody turned as the bed is lies with
their head on the pillow. Nothing else is used: CC0.
"""
import bpy, sys, json, math
lying, out = sys.argv[sys.argv.index("--") + 1:]
people = json.load(open(lying))
BEDS = {
    # who fits, half the length and width inside, the mattress's top, how far from the middle they lie, colours
    "childs-bed": dict(who=("alfie", "kai", "rhys", "kofi"), L=.86, W=.45, T=.42, off=.24, cover="#3fa7a0", trim="#f4d27a", head=.86, foot=.6, edge=.1),
    "adults-bed": dict(who=("sian", "ravi", "grace", "tunde"), L=1.03, W=.55, T=.5, off=.38, cover="#46639c", trim="#f1e6cf", head=1.05, foot=.72, edge=.24),
}
CELL = .02
def mat(name, c, r):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    v = [int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)]; v = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v]
    b.inputs["Base Color"].default_value = (*v, 1); b.inputs["Roughness"].default_value = r; return m
def step(a, b, x): t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)
for name, B in BEDS.items():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    L, W, T = B["L"], B["W"], B["T"]
    wood, white, cover, trim = mat("wood", "#a8713f", .6), mat("sheet", "#fbf6ea", .9), mat("cover", B["cover"], .9), mat("trim", B["trim"], .9)
    pillowcase = mat("pillow", "#e6ecf7", .9)
    top, under = {}, {}
    for w in B["who"]:
        for x, y, z in people[w]:
            fwd, left = -x, -z  # the numbers were read in the stage's mirrored space
            k = (round(left / CELL), round((B["off"] - fwd) / CELL))
            if fwd > .08: top[k] = max(top.get(k, 0), y)
            if fwd < -.1 and abs(left) < .3: under[k] = min(under.get(k, 9), y)
    def finish(o, m, smooth=True):
        o.data.materials.clear(); o.data.materials.append(m)
        for p in o.data.polygons: p.use_smooth = smooth
        return o
    def box(x, y, z, w, d, h, m, bev=.02, seg=2):
        bpy.ops.mesh.primitive_cube_add(size=1, location=(x, y, z + h / 2)); o = bpy.context.object; o.scale = (w, d, h); bpy.ops.object.transform_apply(scale=True)
        q = o.modifiers.new("b", "BEVEL"); q.width = bev; q.segments = seg; bpy.ops.object.modifier_apply(modifier="b"); return finish(o, m, False)
    def ball(x, y, z, r): bpy.ops.mesh.primitive_uv_sphere_add(segments=14, ring_count=8, radius=r, location=(x, y, z)); finish(bpy.context.object, wood)
    for y, h in ((L + .03, B["head"]), (-L - .03, B["foot"])):
        box(0, y, .12, 2 * W + .02, .04, h - .12, wood, .015)
        for s in (1, -1): box(s * (W + .03), y, 0, .07, .07, h + .02, wood, .015); ball(s * (W + .03), y, h + .055, .048)
    for s in (1, -1): box(s * (W + .035), 0, T - .24, .035, 2 * L, .14, wood, .01)
    box(0, 0, T - .2, 2 * W - .01, 2 * L - .01, .2, white, .05, 3)
    def sheet(n, nx, ny, f, m, thick=0):
        v = [f(i / nx, j / ny) for i in range(nx + 1) for j in range(ny + 1)]
        q = [(i * (ny + 1) + j, (i + 1) * (ny + 1) + j, (i + 1) * (ny + 1) + j + 1, i * (ny + 1) + j + 1) for i in range(nx) for j in range(ny)]
        me = bpy.data.meshes.new(n); me.from_pydata(v, [], q); o = bpy.data.objects.new(n, me); bpy.context.collection.objects.link(o)
        if sum(p.normal.z for p in me.polygons) < 0: me.flip_normals()
        bpy.ops.object.select_all(action="DESELECT"); o.select_set(True); bpy.context.view_layer.objects.active = o
        if thick: a = o.modifiers.new("s", "SOLIDIFY"); a.thickness = thick; a.offset = -1; bpy.ops.object.modifier_apply(modifier="s")
        return finish(o, m)
    # The pillow: plump, and pressed in where their heads go.
    ph, p0, p1, pw = .12, L - .42 * L / .86, L - .02, W * .86
    def press(x, y):
        h = 9
        for (i, j), z in under.items():
            d = math.hypot(i * CELL - x, j * CELL - y)
            if d < .12: h = min(h, max(0, z) + max(0, d - .03) * .9)
        return h
    def pillow(u, v):
        x, y = (v - .5) * 2 * pw, p0 + (p1 - p0) * u
        e = (min(1, 4 * u * (1 - u) * 1.35) * min(1, 4 * v * (1 - v) * 1.7)) ** .45
        return (x, y, T - .004 + max(.0, min(ph * e, press(x, y) - .004)) + .012 * min(1, e * 2))
    sheet("pillow", 18, 22, pillow, pillowcase)
    # The covers: over whoever is under them, sloping off like cloth, and tucked over the sides.
    def lump(x, y):
        h = 0
        for (i, j), z in top.items():
            d = math.hypot(i * CELL - x, j * CELL - y)
            if d < .34: h = max(h, z + .022 - max(0, d - .05) * 1.05)
        return h
    y0, y1 = -L + .015, B["off"] - B["edge"]
    memo = {}
    def covers(u, v, up=0):
        y = y0 + (y1 - y0) * u; s = (v - .5) * 2; side = 1 if s > 0 else -1; drop = .12; a = abs(s) * (W + drop); r = .05
        if a < W - r: x, z = a, T
        elif a < W - r + r * math.pi / 2: t = (a - W + r) / r; x, z = W - r + r * math.sin(t), T - r + r * math.cos(t)
        else: x, z = W + .002, T - (a - W) - .02
        k = (round(x * side, 3), round(y, 3)); m = memo[k] if k in memo else memo.setdefault(k, lump(*k)); m *= 1 - step(W - .1, W + .0, x) if a >= W - .1 else 1
        fold = (.005 * math.sin(y * 23 + x * 9 * side) + .004 * math.sin(x * side * 31 + y * 6)) if a < W - r else 0
        return (x * side, y, z + .014 + max(m, 0) + fold + up)
    sheet("covers", 44, 36, lambda u, v: covers(u * .86, v), cover)
    sheet("turned-back sheet", 5, 36, lambda u, v: covers(.86 + .14 * u, v, .008), white, .01)
    sheet("trim", 2, 36, lambda u, v: covers(.845 + .025 * u, v, .012), trim, .008)
    bpy.ops.object.select_all(action="SELECT"); bpy.context.view_layer.objects.active = bpy.data.objects[0]; bpy.ops.object.join(); o = bpy.context.object; o.name = o.data.name = name
    print("BED", name, "triangles", sum(len(p.vertices) - 2 for p in o.data.polygons), "size", [round(x, 2) for x in o.dimensions])
    bpy.ops.export_scene.gltf(filepath=f"{out}/{name}.glb", export_format="GLB", export_texcoords=False)
