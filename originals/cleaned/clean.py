"""Makes five of Backstage's models fit for children (the owner, 25 December 2026).

    python clean.py <folder of the originals> <folder for the clean ones>

- math-book.vrm: the roll-up comes off, its eyes are clear, and its covers, spine and sleeves lose
  every drawing and word but a maths title. Its mouth closes in a
  small smile, on a pale face with no panel across it.
- mr.vrm: the till receipt lists ordinary shopping, and has no square codes.
- lil-teddy.vrm: the knives and words on its chest, the teardrop under its eye and the face with
  crossed-out eyes on its back are painted out.
- mug.glb: the froth becomes hot chocolate with marshmallows.
- rune-stone.glb: the red smears and handprints come off, and the runes spell "run".

The lettering is Aileron (CC0), which comes with Pillow. Needs numpy and Pillow.
"""
import io, json, struct, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

TYPE = {5121: 'u1', 5123: '<u2', 5125: '<u4', 5126: '<f4'}
SIZE = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}


class Model:
    """A .glb or .vrm held as numbers and pictures, and written back whole."""

    def __init__(self, path):
        b = open(path, 'rb').read()
        n = struct.unpack('<I', b[12:16])[0]
        self.j = json.loads(b[20:20 + n])
        self.bin = b[28 + n:]
        self.data = [self._read(a) for a in self.j['accessors']]
        self.pictures = [self._view(i['bufferView']) for i in self.j.get('images', [])]

    def _view(self, i):
        v = self.j['bufferViews'][i]
        o = v.get('byteOffset', 0)
        return self.bin[o:o + v['byteLength']]

    def _read(self, a):
        assert 'sparse' not in a
        v = self.j['bufferViews'][a['bufferView']]
        t = np.dtype(TYPE[a['componentType']])
        c = SIZE[a['type']]
        o = v.get('byteOffset', 0) + a.get('byteOffset', 0)
        step = v.get('byteStride') or t.itemsize * c
        return np.ndarray((a['count'], c), t, self.bin, o, (step, t.itemsize)).copy()

    def picture(self, i):
        return Image.open(io.BytesIO(self.pictures[i]))

    def paint(self, i, image):
        out = io.BytesIO()
        image.save(out, 'WEBP', quality=92, method=6)
        self.pictures[i] = out.getvalue()
        self.j['images'][i]['mimeType'] = 'image/webp'

    def save(self, path):
        out, views = bytearray(), []

        def add(raw, target=None):
            while len(out) % 4:
                out.append(0)
            views.append({'buffer': 0, 'byteOffset': len(out), 'byteLength': len(raw),
                          **({'target': target} if target else {})})
            out.extend(raw)
            return len(views) - 1

        indices = {p['indices'] for m in self.j['meshes'] for p in m['primitives']}
        points = {a for m in self.j['meshes'] for p in m['primitives']
                  for a in [*p['attributes'].values(), *(x for t in p.get('targets', []) for x in t.values())]}
        for k, (a, d) in enumerate(zip(self.j['accessors'], self.data)):
            a.pop('byteOffset', None)
            a['bufferView'] = add(d.tobytes(), 34963 if k in indices else 34962 if k in points else None)
            a['count'] = len(d)
            if 'min' in a:
                a['min'], a['max'] = d.min(0).tolist(), d.max(0).tolist()
        for i, d in zip(self.j.get('images', []), self.pictures):
            i['bufferView'] = add(d)
        while len(out) % 4:
            out.append(0)
        self.j['bufferViews'] = views
        self.j['buffers'] = [{'byteLength': len(out)}]
        t = json.dumps(self.j, separators=(',', ':'), ensure_ascii=False).encode()
        t += b' ' * (-len(t) % 4)
        with open(path, 'wb') as f:
            f.write(struct.pack('<4sII', b'glTF', 2, 28 + len(t) + len(out)))
            f.write(struct.pack('<I4s', len(t), b'JSON') + t)
            f.write(struct.pack('<I4s', len(out), b'BIN\0') + out)


def pieces(points, faces):
    """Each face's piece: faces that share a place are in one."""
    _, at = np.unique(np.round(points, 5), axis=0, return_inverse=True)
    f = at.ravel()[faces]
    label = np.arange(f.max() + 1)
    while True:
        new = label.copy()
        low = label[f].min(1)
        for k in range(3):
            np.minimum.at(new, f[:, k], low)
        new = new[new]
        if (new == label).all():
            return label[f[:, 0]]
        label = new


def drop_faces(model, prim, gone):
    """Takes faces out, and the points that only they used."""
    faces = model.data[prim['indices']].reshape(-1, 3)[~gone]
    used = np.unique(faces)
    to = np.zeros(faces.max() + 1, faces.dtype)
    to[used] = np.arange(len(used))
    model.data[prim['indices']] = to[faces].reshape(-1, 1)
    held = {*prim['attributes'].values(), *(a for t in prim.get('targets', []) for a in t.values())}
    for a in held:
        model.data[a] = model.data[a][used]


def heal(rgb, hole):
    """Fills a hole with the colours round it, softly."""
    levels, c, w = [], rgb * ~hole[..., None], (~hole).astype(float)
    while min(w.shape) > 2:
        levels.append((c, w))
        h, v = (w.shape[0] // 2) * 2, (w.shape[1] // 2) * 2
        c = sum(c[y:h:2, x:v:2] for y in (0, 1) for x in (0, 1))
        w = sum(w[y:h:2, x:v:2] for y in (0, 1) for x in (0, 1))
        s = np.maximum(w, 1)
        c, w = c / s[..., None], w / s
    out = c / np.maximum(w, 1e-6)[..., None]
    for c, w in reversed(levels):
        H, V = w.shape
        big = np.stack([np.asarray(Image.fromarray(out[..., k].astype('f4')).resize((V, H), Image.BILINEAR))
                        for k in range(3)], -1)
        out = c + big * (1 - np.minimum(w, 1))[..., None]
    return np.where(hole[..., None], out, rgb)


def grow(mask, by):
    return np.asarray(Image.fromarray(mask.astype('u1') * 255).filter(ImageFilter.MaxFilter(2 * by + 1))) > 0


def split(image):
    rgba = np.asarray(image.convert('RGBA')).astype(float)
    return rgba[..., :3], rgba[..., 3]


def join(rgb, alpha, like):
    out = np.dstack([np.clip(rgb, 0, 255), alpha]).round().astype('u1')
    return Image.fromarray(out, 'RGBA').convert(like.mode)


def box(x0, y0, x1, y1):
    return slice(round(y0), round(y1)), slice(round(x0), round(x1))


def math_book(model):
    prim = model.j['meshes'][0]['primitives'][0]
    at, uv = (model.data[prim['attributes'][k]] for k in ('POSITION', 'TEXCOORD_0'))
    faces = model.data[prim['indices']].reshape(-1, 3)
    which = pieces(at, faces)
    gone = np.zeros(len(faces), bool)
    for p in np.unique(which):
        i = np.unique(faces[which == p])
        # The roll-up is the piece painted wholly from its own corner of the picture.
        if (uv[i].min(0) > (0.78, 0.02)).all() and (uv[i].max(0) < (0.91, 0.11)).all():
            gone |= which == p
    assert gone.sum() == 256, gone.sum()
    drop_faces(model, prim, gone)
    # The roll-up held one end of the top lip up, showing the teeth. The lip comes down to the bottom
    # one, as the rest of it does, and the cover above it goes back where its picture says it was.
    at, uv = (model.data[prim['attributes'][k]] for k in ('POSITION', 'TEXCOORD_0'))
    faces = model.data[prim['indices']].reshape(-1, 3)
    which = pieces(at, faces)
    book = np.zeros(len(at), bool)
    book[faces[which == np.bincount(which).argmax()]] = True
    lip = book & (at[:, 2] < -0.05) & (at[:, 0] > 0.035) & (at[:, 0] < 0.0875) & (at[:, 1] > 0.6018) & (at[:, 1] < 0.6215)
    over = uv[:, 0] * 1024
    front = lip & (over < 210)
    assert (front.sum(), (lip & ~front).sum()) == (10, 20), (front.sum(), (lip & ~front).sum())
    at[lip & ~front, 1] = 0.6017
    at[front, 1] = 0.6017 + np.maximum(205.5 - over[front], 0) * 0.001556

    old = model.picture(0)
    rgb, alpha = split(old)
    first = rgb.copy()
    r, g, b = np.moveaxis(first, -1, 0)
    k = 2 / 3
    plain = np.zeros(alpha.shape, bool)
    blue, shade, navy = (35, 59, 146), (28, 44, 110), (1, 8, 28)
    worn = (r > 110) & (b < r - 15)

    def fill(where, colour, but):
        s = box(*(x * k for x in where))
        m = (alpha[s] > 0) & ~but[s]
        rgb[s][m] = colour
        plain[s] |= m

    book = (b - r > 40) & (b > 90)  # next to the sleeves: the eyelids
    fill((0, 176, 334, 361), navy, book)
    fill((296, 349, 584, 533), navy, book)
    fill((584, 349, 640, 512), navy, book)
    fill((377, 527, 519, 1113), shade, worn | (r > 180))
    fill((1455, 955, 1536, 1536), shade, worn)
    fill((566, 966, 990, 1450), blue, r > 180)
    fill((566, 1450, 990, 1536), blue, worn | (r > 180))
    fill((3, 1111, 567, 1536), blue, worn & False)
    for y in range(round(549 * k), round(1112 * k)):  # the ruled strip: each row takes its own edge
        s = slice(round(1345 * k), round(1408 * k))
        m = (r[y, s] + g[y, s] + b[y, s] < 150) & (alpha[y, s] > 0)
        rgb[y, s][m] = blue

    # The front cover is on its side in the picture: draw it upright, then turn it.
    wide, tall, big = round(424 * k), round(562 * k), 4
    title = Image.fromarray(first.astype('u1')).crop(tuple(round(v * k) for v in (73, 1188, 107, 1474)))
    title = title.rotate(-90, expand=True)
    cover = Image.new('RGB', (wide * big, tall * big), blue)
    d = ImageDraw.Draw(cover)

    def block(x0, y0, x1, y1, colour, round_=0):
        d.rounded_rectangle([v * big for v in (x0, y0, x1, y1)], round_ * big, fill=colour)

    block(28, 34, wide - 28, 110, navy)
    # The face: down past everything that moves when it talks, so its mouth isn't cut by the panel.
    block(28, 110, wide - 28, 272, (127, 140, 190))
    block(28, 272, wide - 28, tall - 24, (12, 30, 98))
    cover.paste(title.resize((title.width * big * 11 // 10, title.height * big * 11 // 10), Image.LANCZOS),
                (44 * big, 42 * big))
    font = ImageFont.load_default(16 * big)
    d.text((wide * big // 2, 286 * big), 'Numbers and shapes', (255, 255, 255), font, anchor='mm')
    cream, ink = (226, 217, 170), (20, 24, 40)
    y = 302
    for x, dots in ((66, 2), (122, 3)):
        block(x, y, x + 40, y + 40, cream, 5)
        for px, py in {2: ((-1, -1), (1, 1)), 3: ((-1, -1), (0, 0), (1, 1))}[dots]:
            cx, cy = x + 20 + px * 11, y + 20 + py * 11
            d.ellipse([v * big for v in (cx - 4, cy - 4, cx + 4, cy + 4)], fill=ink)
    d.line([v * big for v in (184, 322, 210, 322)], cream, 6 * big)
    d.line([v * big for v in (197, 309, 197, 335)], cream, 6 * big)
    # A small smile, along the join of the lips.
    d.line([v * big for v in (76, 194, 81, 200, 89, 202.5, 190, 202.5, 198, 200, 203, 194)], ink, 3 * big, joint='curve')
    cover = cover.resize((wide, tall), Image.LANCZOS).rotate(90, expand=True)
    x0, y0 = round(5 * k), round(1112 * k)
    s = box(x0, y0, x0 + cover.width, min(1024, y0 + cover.height))
    c = np.asarray(cover).astype(float)[:s[0].stop - s[0].start]
    m = alpha[s] > 0
    rgb[s][m] = c[m]
    plain[s] |= m

    yy, xx = np.mgrid[:1024, :1024]
    # Eyes: white, with a clear round pupil. The two plain red discs are the backs of them.
    eyes = np.zeros(alpha.shape, bool)
    for cx, cy, size, pupil in ((678, 154, 92, 16), (566, 272, 92, 16), (1480, 90, 60, 0), (1040, 1075, 72, 0)):
        away = np.hypot(xx - cx * k, yy - cy * k)
        m = (away < size * k) & (r > 90) & (r > b + 25) & (g < r - 15) | (away < 60 * k) & (pupil > 0)
        rgb[m] = (244, 244, 240)
        eyes |= m
        if pupil:
            t = np.clip(pupil * k - away + 0.5, 0, 1)[..., None]
            rgb[:] = rgb * (1 - t) + np.array((18, 18, 24)) * t
    # Nothing uses the roll-up's corner now, so its paint goes too.
    s = box(803, 22, 930, 108)
    m = ((g > r + 12) | (np.minimum(r, g) > 120) & (b > 185))[s]
    rgb[s][grow(m, 3) & (yy[s] < 104)] = blue
    model.paint(0, join(rgb, alpha, old))

    # The writing is in the shine too.
    old = model.picture(1)
    shine, alpha = split(old)
    shine[grow(plain, 1)] = (0, 205, 0)
    near = (r + g + b < 150) & (xx > 1345 * k) & (xx < 1408 * k) & (yy > 549 * k) & (yy < 1112 * k)
    shine[near] = (0, 205, 0)
    shine[eyes & (shine[..., 1] > 70)] = (0, 50, 0)
    model.paint(1, join(shine, alpha, old))


def receipt(model):
    old = model.picture(0)
    rgb, alpha = split(old)
    k = 2 / 3
    dark = rgb.mean(-1) < 178
    hole = np.zeros(dark.shape, bool)
    rows = ((140, 495, 590, 645), (140, 805, 590, 865), (120, 915, 600, 955))
    for where in rows:
        s = box(*(v * k for v in where))
        hole[s] = grow(dark, 3)[s]
    # Words that were half rubbed out, and still show.
    for where in ((365, 530, 420, 570), (270, 755, 525, 792), (500, 686, 530, 712)):
        hole[box(*(v * k for v in where))] = True
    codes = ((246, 984, 478, 1217), (826, 950, 1062, 1180))
    for where in codes:
        hole[box(*(v * k for v in where))] = True
    rgb = heal(rgb, hole)
    # Where a square code was, the paper's creases come from above it.
    for x0, y0, x1, y1 in codes:
        s = box(*(v * k for v in (x0, y0, x1, y1)))
        h, w = s[0].stop - s[0].start, s[1].stop - s[1].start
        fx, fy = round(836 * k), round(690 * k)
        crease = rgb[fy:fy + h, fx:fx + w]
        soft = np.asarray(Image.fromarray(crease.round().astype('u1')).filter(ImageFilter.GaussianBlur(24))).astype(float)
        edge = np.minimum.outer(np.minimum(np.arange(h), np.arange(h)[::-1]), np.full(w, 99))
        edge = np.minimum(edge, np.minimum(np.arange(w), np.arange(w)[::-1])[None])
        rgb[s] += (crease - soft) * np.clip(edge / 14, 0, 1)[..., None]
    big = 4
    words = Image.new('L', (1024 * big, 1024 * big), 0)
    d = ImageDraw.Draw(words)

    def line(y, left, right, size):
        font = ImageFont.load_default(size * big)
        d.text((108 * big, y * big), left, 255, font, anchor='lm')
        d.text((376 * big, y * big), right, 255, font, anchor='rm')

    shop = (('2 x Apples', 120), ('1 x Bread', 140), ('1 x Milk', 115), ('3 x Bananas', 60))
    for n, (what, pence) in enumerate(shop):
        line(342 + n * 25, what, f'{pence / 100:.2f}', 17)
    line(558, 'Total', f'{sum(p for _, p in shop) / 100:.2f}', 23)
    for x in range(92, 384, 12):
        d.rectangle([v * big for v in (x, 621, x + 6, 624)], fill=255)
    t = np.asarray(words.resize((1024, 1024), Image.LANCZOS)).astype(float)[..., None] / 255
    model.paint(0, join(rgb * (1 - t) + np.array((16, 16, 16)) * t, alpha, old))


def teddy(model):
    old = model.picture(0)
    rgb, alpha = split(old)
    yy, xx = np.mgrid[:1024, :1024] * 1.5
    chest = ((xx - 1055) / 83) ** 2 + ((yy - 1045) / 102) ** 2 < 1
    ink = grow(chest & (rgb[..., 0] < 118) & (rgb[..., 0] - rgb[..., 2] < 45), 3) & chest
    # The blades are nearly the colour of the chest, so all of their corner goes.
    ink |= chest & (abs(xx - 1055) < 60) & (yy > 1034) & (yy < 1134)
    # Only the clean cream round the ink fills it, never the brown fur past the edge.
    cream = chest & ~ink & (rgb[..., 0] > 175)
    rgb = np.where(ink[..., None], heal(rgb, ~cream), rgb)
    # The teardrop, and the face on its back: all of it, so no line of it is left.
    drawn = ((xx - 359) / 13) ** 2 + ((yy - 1151) / 17) ** 2 < 1
    drawn[box(637, 852, 766, 964)] = True
    model.paint(0, join(heal(rgb, drawn), alpha, old))


def mug(model):
    prim = model.j['meshes'][0]['primitives'][0]
    ids = prim['attributes']
    at, uv, normal = (model.data[ids[k]] for k in ('POSITION', 'TEXCOORD_0', 'NORMAL'))
    faces = model.data[prim['indices']].reshape(-1, 3)
    picture = np.asarray(model.picture(0).convert('RGB')).astype(int)
    colour = picture[(uv[:, 1] * 1023).astype(int), (uv[:, 0] * 1023).astype(int)]
    froth = np.unique(faces[(colour[faces].mean(1) > (190, 175, 150)).all(1)])
    assert len(froth) and at[froth, 1].min() > 0.15, at[froth].min(0)
    rim, top = at[froth, 1].min(), at[froth, 1].max()
    # Two new colours, in a corner of the picture that the mug doesn't use: cocoa and marshmallow.
    assert uv.min() * 1024 > 80
    image = model.picture(0).copy()
    ImageDraw.Draw(image).rectangle((0, 0, 39, 39), (78, 42, 27))
    ImageDraw.Draw(image).rectangle((40, 0, 79, 39), (255, 244, 236))
    model.paint(0, image)
    uv[froth] = (20 / 1024, 20 / 1024)
    cream = np.array((60 / 1024, 20 / 1024))
    at[froth, 1] = rim + (at[froth, 1] - rim) * 0.45
    normal[froth] = (normal[froth] * (0.45, 1, 0.45))
    normal[froth] /= np.linalg.norm(normal[froth], axis=1, keepdims=True)
    level = at[froth, 1].max()
    new_at, new_uv, new_n, new_f, base = [at], [uv], [normal], [faces], len(at)
    for cx, cz, turn, size in ((-0.055, 0.045, 0.4, 0.062), (0.06, 0.02, 1.1, 0.058), (-0.01, -0.07, 0.1, 0.06)):
        c, s = np.cos(turn), np.sin(turn)
        for axis in range(3):
            for sign in (-1, 1):
                n = np.zeros(3); n[axis] = sign
                u = np.roll(n, 1) * sign; v = np.cross(n, u)
                quad = np.array([n + a * u + b * v for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]) * size / 2
                quad[:, 1] *= 0.8
                spin = np.array(((c, 0, s), (0, 1, 0), (-s, 0, c)))
                new_at.append(quad @ spin.T + (cx, level + size * 0.12, cz))
                new_n.append(np.tile(spin @ n, (4, 1)))
                new_uv.append(np.tile(cream, (4, 1)))
                new_f.append(np.array(((0, 1, 2), (0, 2, 3))) + base)
                base += 4
    for key, parts in (('POSITION', new_at), ('TEXCOORD_0', new_uv), ('NORMAL', new_n)):
        model.data[ids[key]] = np.concatenate(parts).astype('<f4')
    model.data[prim['indices']] = np.concatenate(new_f).astype('<u2').reshape(-1, 1)
    print('height', np.ptp(model.data[ids['POSITION']][:, 1]), 'was', top - at[:, 1].min())


def rune_stone(model):
    """Red smears and handprints come off, and the carving spells "run", Old Norse for a rune or a secret."""
    parts = [split(model.picture(i)) for i in range(3)]
    stone, shine, bumps = (p[0].copy() for p in parts)
    r, g, b = (stone[..., k] for k in range(3))
    paint = grow((r - np.maximum(g, b) > 9) | (np.minimum(r, g) - b > 34), 3)
    yy, xx = np.mgrid[:1024, :1024]
    old = (abs((yy - 303) * 0.82 + (xx - 304) * 0.57) < 50) & (abs((xx - 304) * 0.82 - (yy - 303) * 0.57) < 165)
    # Patches of clean stone cover the paint, each with a soft edge, all three pictures from the same place.
    rng, size = np.random.default_rng(7), 40
    clean = np.pad((~paint & ~old).astype(float).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    full = clean[size:, size:] - clean[:-size, size:] - clean[size:, :-size] + clean[:-size, :-size]
    inside = np.zeros_like(full, bool)
    inside[20:480, 60:560] = inside[480:900, 520:920] = True
    ys, xs = np.nonzero((full > size * size * 0.985) & inside)
    print('clean places', len(ys))
    ramp = np.minimum(np.arange(size) + 0.5, size - np.arange(size) - 0.5) / (size / 2)
    soft = np.outer(ramp, ramp)[..., None]
    source = [np.where(paint[..., None], heal(p, paint), p) for p in (stone, shine)] + [bumps]
    total, weight = [np.zeros_like(p) for p in source], np.zeros((1024, 1024, 1))
    for y in range(-size // 2, 1024, size // 2):
        for x in range(-size // 2, 1024, size // 2):
            y0, x0, y1, x1 = max(y, 0), max(x, 0), min(y + size, 1024), min(x + size, 1024)
            if y1 <= y0 or x1 <= x0 or not (paint | old)[y0:y1, x0:x1].any():
                continue
            k = rng.integers(len(ys))
            to, at = (slice(y0, y1), slice(x0, x1)), (slice(ys[k], ys[k] + y1 - y0), slice(xs[k], xs[k] + x1 - x0))
            part = soft[y0 - y:y1 - y, x0 - x:x1 - x]
            for out, p in zip(total, source):
                out[to] += p[at] * part
            weight[to] += part
    made = [t / np.maximum(weight, 1e-6) for t in total]
    edge = np.asarray(Image.fromarray((paint * 255).astype('u1')).filter(ImageFilter.GaussianBlur(2))) / 255
    keep = np.maximum(edge, paint)[..., None]
    stone, shine = stone * (1 - keep) + made[0] * keep, shine * (1 - keep) + made[1] * keep
    bumps = np.where(old[..., None], made[2], bumps)
    # The carving. The stone's picture lies on its side and back to front.
    up, right = np.array((-0.82, 0.57)), np.array((0.57, 0.82))
    runes = ([((0, 0), (0, 1)), ((0, 1), (0.46, 0.78), (0, 0.52), (0.46, 0))],
             [((0, 0), (0, 1)), ((0, 1), (0.46, 0.68), (0.46, 0))],
             [((0.23, 0), (0.23, 1)), ((0, 0.64), (0.46, 0.38))])
    cut = Image.new('L', (4096, 4096))
    pen = ImageDraw.Draw(cut)

    def groove(points, wide):
        points = [tuple(float(v) * 4 for v in p) for p in points]
        pen.line(points, fill=255, width=round(wide * 4), joint='curve')
        for x, y in points:
            pen.ellipse((x - wide * 2, y - wide * 2, x + wide * 2, y + wide * 2), fill=255)

    middle, tall, gap = np.array((304.0, 303.0)), 92, 122
    for n, rune in enumerate(runes):
        foot = middle + up * (gap * (1 - n) - tall / 2) - right * tall * 0.23
        for stroke in rune:
            groove([foot + right * a * tall + up * b * tall for a, b in stroke], 10)
    for side in (-1, 1):
        groove([middle + right * side * 52 + up * end * 185 for end in (-1, 1)], 5)
    cut = np.asarray(cut.resize((1024, 1024), Image.LANCZOS)).astype(float) / 255
    ochre = np.array((140, 52, 36)) * (0.65 + 0.5 * stone.mean(-1, keepdims=True) / 150)
    stone += (ochre - stone) * (cut * 0.85)[..., None]
    deep = np.asarray(Image.fromarray((cut * 255).astype('u1')).filter(ImageFilter.GaussianBlur(1.5))) / 255
    dy, dx = np.gradient(deep)
    normal = bumps / 127.5 - 1 + np.dstack((dx * 3.2, -dy * 3.2, np.zeros_like(dx)))
    bumps = (normal / np.linalg.norm(normal, axis=-1, keepdims=True) + 1) * 127.5
    for i, rgb in enumerate((stone, shine, bumps)):
        model.paint(i, join(rgb, parts[i][1], model.picture(i)))


if __name__ == '__main__':
    before, after = sys.argv[1:3]
    for name, change in (('math-book.vrm', math_book), ('mr.vrm', receipt), ('lil-teddy.vrm', teddy), ('mug.glb', mug), ('rune-stone.glb', rune_stone)):
        m = Model(f'{before}/{name}')
        change(m)
        m.save(f'{after}/{name}')
        print(name)
