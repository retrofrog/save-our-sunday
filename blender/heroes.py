"""Models, animates and renders Bubu (panda) and Dudu (bear) for Save Our Sunday.

blender -b --factory-startup -P blender/heroes.py -- OUT_DIR MODE who:outfit [who:outfit ...]
MODE: portrait (one large picture), sheet (every animation frame), blend (save a .blend to edit)
Then run scripts/pack_heroes.py to turn the frames into assets/*.webp.
"""
import bpy, math, os, sys
from mathutils import Vector, Matrix

args = sys.argv[sys.argv.index('--') + 1:]
OUT, MODE, LOOKS = args[0], args[1] if len(args) > 1 else '', [a.split(':') for a in args[2:]]
TAU, INK = math.pi * 2, '#3b1f3f'
FW, FH = 240, 264                      # one sprite frame, in pixels
YAWS = [0, 32, 60, 126, 180]           # walking: towards the camera ... away from it
WALK, IDLE, HUG, ROLL = 24, 32, 12, 12

# ---------- materials ----------
def lin(h):
    h = h.lstrip('#'); h = h if len(h) == 6 else ''.join(x * 2 for x in h); v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4 for c in v] + [1]

MATS = {}
def toon(col):
    """Soft two-tone shading with a plum shadow, like the 2D art around it."""
    if col in MATS: return MATS[col]
    m = bpy.data.materials.new(col); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links; n.clear()
    d = n.new('ShaderNodeBsdfDiffuse'); d.inputs[0].default_value = (1, 1, 1, 1)
    s = n.new('ShaderNodeShaderToRGB'); r = n.new('ShaderNodeValToRGB'); e = n.new('ShaderNodeEmission'); o = n.new('ShaderNodeOutputMaterial')
    c = lin(col); sh = lin('#46145f'); k = .3
    dark = [c[i] * .62 * (1 - k * .5) + sh[i] * k * .35 for i in range(3)] + [1]
    lite = [min(1, c[i] * 1.06 + .025) for i in range(3)] + [1]
    el = r.color_ramp.elements; el[0].position, el[0].color = .12, dark; el[1].position, el[1].color = .42, c
    x = el.new(.95); x.color = lite
    l.new(d.outputs[0], s.inputs[0]); l.new(s.outputs[0], r.inputs[0]); l.new(r.outputs[0], e.inputs[0]); l.new(e.outputs[0], o.inputs[0])
    MATS[col] = m; return m

def ink():
    if 'ink' in MATS: return MATS['ink']
    m = bpy.data.materials.new('ink'); m.use_nodes = True; n = m.node_tree.nodes; n.clear()
    e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = lin(INK); o = n.new('ShaderNodeOutputMaterial'); m.node_tree.links.new(e.outputs[0], o.inputs[0])
    m.use_backface_culling = True; MATS['ink'] = m; return m

# ---------- shapes ----------
def obj(name, verts, faces, col, par, loc=(0, 0, 0), rot=(0, 0, 0), line=.032, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.validate(); me.update()
    if smooth:
        for p in me.polygons: p.use_smooth = True
    import bmesh
    b = bmesh.new(); b.from_mesh(me); bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(me); b.free()
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_euler = rot
    me.materials.append(toon(col))
    if line:
        me.materials.append(ink()); s = o.modifiers.new('outline', 'SOLIDIFY'); s.thickness = line; s.offset = 1; s.use_flip_normals = True; s.use_rim = False; s.material_offset = 1
    return o

def ball(col, par, loc, size, rot=(0, 0, 0), line=.032, seg=36, sq=1.0):
    """Ellipsoid; sq below 1 makes it a rounder box."""
    if not hasattr(size, '__len__'): size = (size,) * 3
    f = lambda v: math.copysign(abs(v) ** sq, v); R = seg // 2; V = []; F = []
    for i in range(R + 1):
        t = math.pi * i / R
        for j in range(seg):
            p = TAU * j / seg; V.append((f(math.sin(t)) * f(math.cos(p)) * size[0], f(math.sin(t)) * f(math.sin(p)) * size[1], f(math.cos(t)) * size[2]))
    for i in range(R):
        for j in range(seg): a, b = i * seg + j, i * seg + (j + 1) % seg; F.append((a, b, b + seg, a + seg))
    return obj('ball', V, F, col, par, loc, rot, line)

def lathe(col, par, prof, loc=(0, 0, 0), rot=(0, 0, 0), sy=.88, line=.032, seg=48, wave=0, n=12):
    if wave: seg = 144
    """Spin a (radius, z) profile; wave scallops the last ring."""
    V = []; F = []
    for k, (r, z) in enumerate(prof):
        for j in range(seg):
            p = TAU * j / seg; w = wave * abs(math.sin(p * n / 2)) if k >= len(prof) - 1 else 0
            V.append((r * math.cos(p), r * sy * math.sin(p), z - w))
    for k in range(len(prof) - 1):
        for j in range(seg): a, b = k * seg + j, k * seg + (j + 1) % seg; F.append((a, b, b + seg, a + seg))
    return obj('lathe', V, F, col, par, loc, rot, line)

def tube(col, par, pts, r, line=.02, seg=10, taper=None):
    """Round tube through points."""
    P = [Vector(p) for p in pts]; D = []
    for i in range(len(P) - 1):
        for s in range(5):
            t = s / 5; a, b, c, d = P[max(0, i - 1)], P[i], P[i + 1], P[min(len(P) - 1, i + 2)]
            D.append(.5 * ((2 * b) + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    D.append(P[-1]); V = []; F = []; N = len(D); up = Vector((.13, .3, .94)).normalized()
    for i, p in enumerate(D):
        t = (D[min(N - 1, i + 1)] - D[max(0, i - 1)]).normalized(); u = t.cross(up)
        u = u.normalized() if u.length > .01 else Vector((1, 0, 0)); v = t.cross(u); q = i / (N - 1); w = r * (taper(q) if taper else 1)
        for j in range(seg): a = TAU * j / seg; V.append(tuple(p + (u * math.cos(a) + v * math.sin(a)) * w))
    for i in range(N - 1):
        for j in range(seg): a, b = i * seg + j, i * seg + (j + 1) % seg; F.append((a, b, b + seg, a + seg))
    F.append(tuple(range(seg))); F.append(tuple(range((N - 1) * seg, N * seg)))
    return obj('tube', V, F, col, par, line=line)

def plate(col, par, pts, d, loc, rot=(0, 0, 0), line=.02):
    """Flat outline in x,z pushed out along y."""
    n = len(pts); V = [(x, -d / 2, z) for x, z in pts] + [(x, d / 2, z) for x, z in pts]
    F = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)]
    return obj('plate', V, F, col, par, loc, rot, line, smooth=False)

STAR = lambda r: [(math.sin(i / 10 * TAU) * (r if i % 2 == 0 else r * .52), math.cos(i / 10 * TAU) * (r if i % 2 == 0 else r * .52)) for i in range(10)]
HEART = lambda s: [(s * .062 * 16 * math.sin(t) ** 3, s * .062 * (13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t))) for t in [i / 28 * TAU for i in range(28)]]

def empty(name, par, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(o); o.parent = par; o.location = loc; o.rotation_mode = 'XYZ'; return o

# ---------- the pair ----------
HEAD, SQ, HC = (.79, .6, .56), .84, .46  # head size, how boxy it is, height of its centre above the neck
TOR = (.43, .37, .44)                 # body size

E2 = 2 / SQ
def on_head(x, z, out=0.):
    """Point on the front of the head; x and z are measured from its centre."""
    q = max(0, 1 - abs(x / HEAD[0]) ** E2 - abs(z / HEAD[2]) ** E2); return (x, -HEAD[1] * q ** (SQ / 2) - out, HC + z)
def face_rot(x, z):                    # turn a flat feature so it lies on the head
    e = .02; a, b, c, d = (Vector(on_head(*q)) for q in ((x - e, z), (x + e, z), (x, z - e), (x, z + e)))
    return Vector((0, -1, 0)).rotation_difference((b - a).cross(d - c).normalized()).to_euler()
def head_top(x):                       # height of the head above the hat's origin
    return HEAD[2] * max(0, 1 - abs(x / HEAD[0]) ** E2) ** (SQ / 2) - .44
def on_body(a, z, out=.0):
    q = math.sqrt(max(0, 1 - (z / TOR[2]) ** 2)); return (math.sin(a) * (TOR[0] * q + out), -math.cos(a) * (TOR[1] * q + out), z)
def band(col, P, z0, z1, out=.012, line=0):
    return lathe(col, P['torso'], [((TOR[0] * math.sqrt(max(0, 1 - (z / TOR[2]) ** 2)) + out), z) for z in [z0 + (z1 - z0) * i / 8 for i in range(9)]], sy=TOR[1] / TOR[0], line=line)

def build(who, fit):
    B = who == 'dudu'; P = {}
    fur, dark, belly = ('#cf9870', '#5b3026', '#f2cfa6') if B else ('#fffcf7', '#3a2530', '#fffcf7')
    limb = fur if B else dark
    root = P['root'] = empty('root', None); mid = P['mid'] = empty('mid', root, (0, 0, .95)); hip = P['hip'] = empty('hip', mid, (0, 0, -.95))
    tor = P['torso'] = empty('torso', hip, (0, 0, .64)); head = P['head'] = empty('head', tor, (0, 0, .3)); hat = P['hat'] = empty('hat', head, (0, 0, HC + .44 + {'berry': .07, 'barista': .07, 'ranger': .14, 'bee': .11 if B else .0, 'pyj': .06}.get(fit, 0)))
    if fit not in ('star', 'rain') and (B or fit != 'bee'): hat.scale = (1.12, 1.04, 1)
    top, leg, sleeve = fur, limb, limb
    if fit == 'polos' and not B: limb = leg = sleeve = '#fffcf7'
    if fit == 'kantor': top, sleeve = '#ffffff', '#ffffff'; leg = '#4a5a86' if B else dark
    if fit == 'berry': top, sleeve = '#ffd9e2', '#ffb7c8'
    if fit == 'rain': top, sleeve, leg = '#ffd042', '#ffd042', '#26a6a0'
    if fit == 'barista': top, sleeve = '#fff3df', '#fff3df'
    if fit == 'ranger': top, sleeve = '#e0524a', '#e0524a'
    if fit == 'pyj': top = sleeve = leg = '#8ec5ea' if B else '#cdbaf5'
    if fit == 'bee': top, sleeve, leg = ('#f7b43a', '#f7b43a', fur) if B else ('#ffd042', '#ffd042', dark)
    if fit == 'star': top = sleeve = '#4a6fc4' if B else '#9a66d6'; leg = '#ffd042'
    w = 1.07 if B else 1
    ball(top, tor, (0, 0, 0), (TOR[0] * w, TOR[1] * w, TOR[2]))
    if B and fit == 'ranger': ball(belly, tor, (0, -.07, -.04), (.27, .335, .36), line=0)
    for s, k in ((-1, 'L'), (1, 'R')):
        lg = P['leg' + k] = empty('leg' + k, hip, (s * .19 * w, 0, .38))
        ball(leg, lg, (0, 0, -.13), (.165, .17, .21)); ball('#3a7d78' if fit == 'rain' else leg, lg, (0, -.055, -.275), (.18, .23, .115))
        if B and fit in ('barista', 'ranger', 'bee'): ball(belly, lg, (0, -.27, -.262), (.1, .03, .062), line=0)
        if fit == 'rain': lathe('#8be0d2', lg, [(.17, -.05), (.195, -.05), (.195, -.11), (.17, -.11)], sy=1, line=.02)
        if fit == 'pyj': lathe('#fff6e0', lg, [(.12, -.17), (.178, -.17), (.178, -.22), (.12, -.22)], sy=1, line=.016)
        ar = P['arm' + k] = empty('arm' + k, tor, (s * .36 * w, 0, .2))
        ball(sleeve, ar, (0, 0, -.13), (.145, .145, .235)); ball(limb if fit != 'barista' else fur, ar, (0, -.01, -.33), (.132, .135, .135))
        if fit in ('berry', 'barista', 'rain', 'star', 'pyj'):
            c = {'berry': '#ff8fab', 'barista': '#e2cba6', 'rain': '#eba825', 'star': '#ffd042', 'pyj': '#fff6e0'}[fit]
            lathe(c, ar, [(.1, -.2), (.155, -.2), (.155, -.26), (.1, -.26)], sy=1, line=.018)
    # head: wide and low, dot eyes, big round cheeks
    ball(fur, head, (0, 0, HC), HEAD, sq=SQ, seg=56)
    for s, k in ((-1, 'L'), (1, 'R')):
        e = P['ear' + k] = empty('ear' + k, head, (s * .54, .02, HC + .4))
        ball(fur if B else dark, e, (s * .03, 0, .05), (.19, .13, .185))
        if B: ball(dark, e, (s * .03, -.075, .045), (.115, .065, .11), line=0)
        x, z = s * .29, -.03
        ey = P['eye' + k] = empty('eye' + k, head, on_head(x, z)); ey.rotation_euler = face_rot(x, z)
        ball('#35201f', ey, (0, 0, 0), (.066, .035, .074), line=0); ball('#ffffff', ey, (-.02, -.026, .026), (.02, .014, .022), line=0)
        hp = P['joy' + k] = empty('joy' + k, head, on_head(x, z, .012)); hp.rotation_euler = face_rot(x, z)
        tube('#35201f', hp, [(-.085, 0, -.03), (-.045, -.008, .035), (0, -.01, .055), (.045, -.008, .035), (.085, 0, -.03)], .021, line=0)
        c = (s * .475, -.2); ball('#f8b45c' if B else '#ffaab2', head, on_head(*c, -.018), (.135, .032, .125), rot=face_rot(*c), line=0)
    ball('#5b3026' if B else '#3a2530', head, on_head(0, -.075, -.004), (.034, .022, .024), line=0)
    lip = lambda par, z: [tube('#35201f', par, [on_head(0, z + .02, .006), on_head(s * .02, z - .01, .006), on_head(s * .048, z - .014, .006), on_head(s * .07, z + .014, .006)], .013, line=0) for s in (-1, 1)]
    lip(empty('lips', head), -.125)
    m = P['mouth'] = empty('mouth', head)
    g = P['grin'] = empty('grin', head); ball('#5b1f2c', g, on_head(0, -.185, -.01), (.054, .026, .066), line=0); ball('#ff8492', g, on_head(0, -.2, .004), (.038, .018, .04), line=0)
    outfit(P, who, fit, B, tor, head, hat, fur, dark)
    return P

def bow(col, knot, tor, z=.27, s=1.):
    for e in (-1, 1): ball(col, tor, (e * .095 * s, -.335, z), (.1 * s, .045, .075 * s), rot=(0, e * .25, 0), line=.018, sq=.8)
    ball(knot, tor, (0, -.365, z), (.042 * s, .04, .046 * s), line=.016)

def outfit(P, who, fit, B, tor, head, hat, fur, dark):
    if fit == 'polos':
        c, dk = ('#4fa3d9', '#3a82b5') if B else ('#ff7f9c', '#e0607f')
        lathe(c, tor, [(.3, .4), (.4, .36), (.42, .27), (.36, .2), (.28, .2)], sy=.9); k = P['bag'] = empty('bag', tor, (.2, -.32, .24)); ball(dk, k, (0, -.03, 0), (.085, .06, .075), line=.018); plate(c, k, [(-.07, .0), (.07, .0), (.1, -.27), (-.06, -.27)], .06, (0, -.03, 0), (-.12, .1, 0), line=.022)
        ball(dark, tor, (0, .42, -.2), .1, line=.024)
    if fit == 'kantor':
        c = '#4a5a86' if B else '#ff7f9c'
        for e in (-1, 1): plate('#ffffff', tor, [(0, .02), (e * .16, .09), (e * .17, .0), (e * .05, -.07)], .035, (0, -.345, .24), (-.35, 0, 0), line=.016)
        if B:
            plate('#e0524a', tor, [(-.045, .2), (.045, .2), (.075, -.12), (0, -.2), (-.075, -.12)], .03, (0, -.4, .06), (-.09, 0, 0), line=.018); ball('#c23a3a', tor, (0, -.375, .25), (.05, .035, .04), line=.016)
            lathe('#4a5a86', tor, [(.445, -.1), (.46, -.2), (.4, -.34)], sy=.87); band('#2f3a5c', P, -.13, -.07, .03, line=.012)
        else:
            lathe('#5b6fa8', tor, [(.42, .0), (.455, -.12), (.5, -.29)], sy=.88); bow(c, '#e0607f', tor, .25)
        tube('#3fa9a0', tor, [(-.2, -.3, .3), (-.16, -.385, .1), (-.1, -.42, -.02)], .014, line=0); tube('#3fa9a0', tor, [(.16, -.32, .3), (.04, -.4, .1), (-.06, -.425, -.02)], .014, line=0)
        k = P['bag'] = empty('bag', tor, (-.08, -.43, -.02)); plate('#ffffff', k, [(-.075, 0), (.075, 0), (.075, -.17), (-.075, -.17)], .025, (0, -.01, 0), line=.016); plate('#8fd0f0', k, [(-.045, -.03), (.045, -.03), (.045, -.1), (-.045, -.1)], .03, (0, -.014, 0), line=0)
        if not B:
            for e in (-1, 1): x = e * .29; o = empty('g', head, on_head(x, -.03, .05)); o.rotation_euler = face_rot(x, -.03); tube('#c23a55', o, [(math.cos(a / 14 * TAU) * .125, 0, math.sin(a / 14 * TAU) * .125) for a in range(15)], .016, line=0)
            tube('#c23a55', head, [on_head(-.17, -.02, .045), on_head(0, .0, .05), on_head(.17, -.02, .045)], .015, line=0)
    if fit == 'berry':
        lathe('#6fb3ee', tor, [(.385, .1), (.425, .02), (.46, -.1), (.53, -.27)], sy=.88, wave=.03, n=16); lathe('#ffffff', tor, [(.515, -.245), (.545, -.27), (.55, -.31)], sy=.88, wave=.035, n=18, line=.018)
        plate('#6fb3ee', tor, [(-.17, -.12), (.17, -.12), (.15, .16), (-.15, .16)], .05, (0, -.375, 0), (-.08, 0, 0))
        for e in (-1, 1): ball('#ffd166', tor, (e * .115, -.41, .12), .03, line=.012)
        bow('#f0465f', '#c93a55', tor, .25)
        b = P['bag'] = empty('bag', tor, (.45, -.12, -.02)); lathe('#fff', b, [(0, .13), (.05, .13), (.05, .07), (.1, .02), (.1, -.16), (0, -.17)], sy=.9, line=.022); lathe('#5b9be6', b, [(0, .17), (.06, .17), (.06, .11), (0, .11)], sy=1, line=.016); lathe('#8cc0f5', b, [(.104, -.04), (.104, -.12)], sy=.9, line=0)
        tube('#c98a4a', tor, [(-.27, -.2, .27), (-.05, -.4, .1), (.2, -.39, -.02), (.42, -.18, .08)], .02, line=.012)
        lathe('#f0465f', hat, [(0, .22), (.12, .215), (.28, .17), (.42, .06), (.47, -.04), (.44, -.12), (.3, -.13)], rot=(.04, -.13, 0), sy=.95)
        for i in range(16):
            a = i * 2.4; r = .16 + .022 * (i % 11); z = .215 - (r - .12) * .28 if r < .28 else .17 - (r - .28) * .79; ball('#ffe3a0', hat, (math.cos(a) * r, math.sin(a) * r * .95, z + .01), (.016, .016, .02), line=0)
        for i in range(5): a = i / 5 * TAU; ball('#7cc24e', hat, (math.cos(a) * .1, math.sin(a) * .1, .225), (.11, .042, .022), rot=(0, .28, a), line=.014)
        tube('#5c9f3c', hat, [(0, 0, .21), (.01, 0, .28), (.05, 0, .33)], .025, line=.014)
    if fit == 'rain':
        lathe('#ffd042', tor, [(.4, .05), (.45, -.1), (.52, -.29)], sy=.88); lathe('#eba825', tor, [(.515, -.27), (.535, -.33)], sy=.88, line=.018)
        tube('#eba825', tor, [(0, -.38, .2), (0, -.415, 0), (0, -.45, -.26)], .014, line=0)
        for z in (.12, -.02, -.16): ball('#fff', tor, (.05, -.4 - (.12 - z) * .2, z), (.032, .02, .032), line=.012)
        # hood: a shell that stays behind the face
        g = lambda v: math.copysign(abs(v) ** SQ, v); V = []; F = []; S = 56; R = 16
        for i in range(R + 1):
            t = math.radians(64 + (180 - 64) * i / R)
            for j in range(S): p = TAU * j / S; V.append((g(math.sin(t)) * g(math.cos(p)) * (HEAD[0] + .06), -g(math.cos(t)) * (HEAD[1] + .07), HC + .02 + g(math.sin(t)) * g(math.sin(p)) * (HEAD[2] + .07)))
        for i in range(R):
            for j in range(S): a, b = i * S + j, i * S + (j + 1) % S; F.append((a, b, b + S, a + S))
        obj('hood', V, F, '#ffd042', head)
        t = math.radians(63); tube('#eba825', head, [(g(math.sin(t)) * g(math.cos(TAU * j / 24)) * (HEAD[0] + .06), -g(math.cos(t)) * (HEAD[1] + .07), HC + .02 + g(math.sin(t)) * g(math.sin(TAU * j / 24)) * (HEAD[2] + .07)) for j in range(25)], .034, line=.018)
        for i, a in enumerate((.5, 2.4)): ball('#6fb84a' if i else '#8fd05e', hat, (math.cos(a) * .1, 0, .2), (.12, .05, .025), rot=(0, -.5 if not i else .5, 0), line=.016)
        s = P['staff'] = empty('staff', P['armR'], (.03, -.13, -.34)); tube('#7fb23e', s, [(0, 0, -.36), (0, 0, .2), (.02, 0, .95)], .038, line=.022)
        for z in (-.15, .15, .45, .75): ball('#dff0a4', s, (0, 0, z), (.046, .046, .016), line=.012)
        for a in (.5, 2.5): ball('#8fd05e', s, (math.cos(a) * .12, 0, .96), (.13, .03, .045), rot=(0, -.5 if a < 1 else .5, 0), line=.016)
    if fit == 'barista':
        lathe('#2f6b58', tor, [(.462, .02), (.475, -.1), (.465, -.24), (.42, -.34)], sy=.87)
        plate('#2f6b58', tor, [(-.21, -.1), (.21, -.1), (.17, .2), (-.17, .2)], .05, (0, -.4, 0), (-.1, 0, 0)); band('#23513f', P, -.02, .03, .056)
        for e in (-1, 1): tube('#2f6b58', tor, [(e * .15, -.395, .18), (e * .2, -.3, .28), (e * .2, -.1, .36)], .024, line=.012)
        lathe('#fff3df', tor, [(0, .05), (.075, .05), (.06, -.05), (0, -.055)], loc=(-.01, -.435, .09), sy=.45, line=.014); tube('#fff3df', tor, [(.055, -.445, .12), (.1, -.445, .1), (.055, -.445, .06)], .012, line=.008)
        plate('#e0524a', tor, HEART(.03), .02, (-.01, -.475, .09), line=0); bow('#e0524a', '#b43643', tor, .28)
        lathe('#7a4a2c', hat, [(0, .2), (.15, .195), (.33, .15), (.49, .04), (.52, -.05), (.46, -.13), (.3, -.14)], rot=(.04, -.12, 0), sy=.93); tube('#573118', hat, [(0, 0, .18), (.01, 0, .24), (.05, 0, .28)], .028, line=.014)
        ball('#f3cd94', hat, (.2, -.33, .09), (.055, .03, .075), rot=(-.6, .4, 0), line=.014); tube('#a8713c', hat, [(.19, -.362, .13), (.21, -.37, .09), (.2, -.36, .05)], .009, line=0)
    if fit == 'ranger':
        for e in (-1, 1): tube('#b43643', tor, [(e * .2, -.32, .28), (e * .25, -.36, .05), (e * .24, -.35, -.2)], .02, line=0)
        tube('#6b3f20', tor, [(-.26, -.2, .3), (-.05, -.42, .1), (.22, -.38, -.1), (.44, -.12, -.16)], .027, line=.014)
        b = P['bag'] = empty('bag', tor, (.47, -.12, -.14)); ball('#6b3f20', b, (0, 0, -.06), (.13, .085, .125), sq=.6, line=.022); ball('#8c5830', b, (0, -.02, .0), (.135, .09, .065), sq=.6, line=.018); ball('#ffd042', b, (0, -.112, -.05), .028, line=.01)
        lathe('#8a9c48', hat, [(0, .3), (.18, .29), (.26, .2), (.29, .02), (.29, -.03), (.5, -.05), (.52, -.075), (.29, -.09)], rot=(.03, -.1, 0), sy=.95); lathe('#ffd042', hat, [(.292, .07), (.306, .07), (.306, -.02), (.292, -.02)], rot=(.03, -.1, 0), sy=.95, line=.012)
        ball('#ff8a5c', hat, (.29, -.12, .2), (.05, .024, .19), rot=(0, .45, 0), line=.016)
    if fit == 'pyj':
        c, dk = ('#8ec5ea', '#5f9fd0') if B else ('#cdbaf5', '#a48fd8')
        tube(dk, tor, [on_body(0, .3, .02), on_body(0, .05, .035), on_body(0, -.3, .035)], .012, line=0)
        for z in (.17, 0, -.17): ball('#fff6e0', tor, on_body(.07, z, .035), (.03, .02, .03), line=.01)
        for a, z in ((-.6, .15), (-.9, -.08), (-.45, -.2), (.55, .12), (.95, -.05), (.5, -.2), (2.2, .1), (2.9, -.05), (3.7, .12), (3.3, -.2), (4.3, -.1)):
            plate('#fff6e0', tor, HEART(.045) if B else STAR(.05), .012, on_body(a, z, .035 if B else .012), (0, 0, a), line=0)
        for e in (-1, 1): plate('#fff6e0', tor, [(0, 0), (e * .17, .05), (e * .15, .13), (0, .06)], .03, (0, -.33, .22), (-.35, 0, 0), line=.014)
        tube(c, hat, [(0, .02, -.06), (.01, .02, .08), (.08, .01, .22), (.25, -.02, .31), (.45, -.07, .27), (.6, -.12, .12)], .42, seg=28, line=.032, taper=lambda q: max(.06, (1 - q) ** 1.9 + .06))
        lathe('#fff6e0', hat, [(.36, .03), (.46, .03), (.49, -.03), (.46, -.09), (.36, -.09)], sy=.92); p = P['pom'] = empty('pom', hat, (.62, -.13, .06)); ball('#fff6e0', p, (0, 0, 0), .105)
    if fit == 'bee' and not B:
        band('#4a3327', P, .07, .17, .012); band('#4a3327', P, -.13, -.02, .012); band('#4a3327', P, -.33, -.23, .012)
        for e, k in ((-1, 'wL'), (1, 'wR')):
            q = P[k] = empty(k, tor, (e * .16, .33, .14)); ball('#e4f6ff', q, (e * .27, .05, .12), (.29, .035, .18), rot=(0, -e * .45, 0), line=.024); ball('#d3eefb', q, (e * .21, .05, -.09), (.19, .03, .12), rot=(0, e * .3, 0), line=.02)
        for e in (-1, 1): tube('#4a3327', hat, [(e * .15, 0, -.02), (e * .15, 0, .16), (e * .27, -.03, .29)], .022, line=.014); ball('#ffd042', hat, (e * .29, -.03, .32), .075)
        tube('#4a3327', hat, [(x / 10, 0, head_top(x / 10) + .015) for x in range(-6, 7, 2)], .032, line=.014)
    if fit == 'bee' and B:
        lathe('#ffdf8a', tor, [(.2, .385), (.36, .27), (.45, .13), (.475, .06)], sy=.87, wave=.13, n=9, line=.02)
        ball('#fff3d0', tor, (0, -.385, -.1), (.2, .05, .115), sq=.55, line=.018); plate('#f0566b', tor, HEART(.065), .02, (0, -.44, -.095), line=0)
        lathe('#f4cf74', hat, [(0, .24), (.17, .23), (.26, .15), (.29, .0), (.29, -.03), (.56, -.06), (.58, -.085), (.29, -.09)], sy=.95); lathe('#f0566b', hat, [(.292, .07), (.306, .07), (.306, -.02), (.292, -.02)], sy=.95, line=.012)
        ball('#ffd042', hat, (.17, -.12, .29), (.1, .07, .07), line=.018); band2 = [ball('#4a3327', hat, (.17 + x, -.12, .29), (.014, .073 - abs(x) * .4, .073 - abs(x) * .4), line=0) for x in (-.03, .03)]; ball('#e4f6ff', hat, (.15, -.1, .38), (.05, .03, .06), line=.012)
    if fit == 'star':
        band('#ffd042', P, -.16, -.08, .02 + (.02 if B else 0), line=.014); ball('#fff3c4', tor, (0, -.4, -.12), (.07, .035, .055), sq=.6, line=.014); plate('#ffd042', tor, STAR(.12), .035, (0, -.375, .08), (-.1, 0, 0), line=.016)
        g = lambda v: math.copysign(abs(v) ** SQ, v); rr = (1 - (.29 / HEAD[2]) ** E2) ** (SQ / 2)
        cp = P['cape'] = empty('cape', tor, (0, .16, .28)); V = []; F = []; nx, nz = 14, 10
        for i in range(nz + 1):
            q = i / nz
            for j in range(nx + 1): a = (j / nx - .5) * 2; V.append((a * (.3 + .36 * q), .17 + .16 * q - .2 * a * a * (1 - q * .4) + .025 * math.sin(a * 9) * q, -q * .8))
        for i in range(nz):
            for j in range(nx): a = i * (nx + 1) + j; F.append((a, a + 1, a + nx + 2, a + nx + 1))
        o = obj('cape', V, F, '#ff9d4a' if B else '#f0566b', cp, line=0); s = o.modifiers.new('thick', 'SOLIDIFY'); s.thickness = .035; o.data.materials.append(ink()); s = o.modifiers.new('outline', 'SOLIDIFY'); s.thickness = .028; s.offset = 1; s.use_flip_normals = True; s.material_offset = 1
        tube('#ffd042', tor, [(-.27, -.12, .3), (-.12, -.31, .27), (.12, -.31, .27), (.27, -.12, .3)], .03, line=.014)
        tube('#ffd042', hat, [(rr * (HEAD[0] + .015) * g(math.cos(i / 24 * TAU)), rr * (HEAD[1] + .015) * g(math.sin(i / 24 * TAU)), -.15) for i in range(25)], .034, line=.018); plate('#fff3c4', hat, STAR(.15), .05, (0, on_head(0, .29)[1] - .045, -.13), (-.2, 0, 0), line=.024); ball('#4a9be8' if B else '#f0566b', hat, (0, on_head(0, .29)[1] - .085, -.13), .042, line=.012)

# ---------- animation ----------
def pose(P, anim, ph, yaw):
    s, c = math.sin(ph * TAU), math.cos(ph * TAU); s2, c2 = math.sin(ph * TAU * 2), math.cos(ph * TAU * 2)
    R = lambda k, x=0., y=0., z=0.: setattr(P[k], 'rotation_euler', (x, y, z)) if k in P else None
    P['root'].rotation_euler = (0, 0, math.radians(yaw)); R('mid'); P['mid'].location = (0, 0, .95); P['mid'].scale = (1, 1, 1); P['hip'].scale = (1, 1, 1); P['torso'].scale = (1, 1, 1)
    joy = anim == 'hug'; shut = 1.
    for k, e in (('L', -1), ('R', 1)): P['leg' + k].location.z = .38
    if anim == 'walk':
        P['mid'].location.z = .95 + .05 * (1 - c2) / 2 + .012
        R('hip', .07, s * .075, s * .1); R('torso', 0, 0, -s * .14); k = 1 + .022 * math.cos(ph * TAU * 2 + 2.6); P['torso'].scale = (1 / k ** .5, 1 / k ** .5, k)
        for q, e in (('L', 1), ('R', -1)):
            R('leg' + q, -e * s * .72, 0, 0); P['leg' + q].location.z = .38 + .085 * max(0, e * c) ** 1.4
            R('arm' + q, e * s * .8 - .12, e * .3 + .04 * s2, 0)
        lag = math.sin(ph * TAU - .7); R('head', -.05 + .035 * s2, -s * .05, s * .05); R('hat', .03 * math.sin(ph * TAU * 2 - .9), -lag * .055, 0)
        for q, e in (('L', -1), ('R', 1)): R('ear' + q, .09 * math.sin(ph * TAU * 2 - 1), e * .03 + lag * .05, 0)
        R('bag', .12 * s2, lag * .2, 0); R('pom', 0, .4 * lag, 0); R('cape', .38 + .1 * math.sin(ph * TAU * 2 - .8), 0, lag * .1); fl = math.sin(ph * TAU * 6) * .4
    else:
        fl = math.sin(ph * TAU * (8 if anim == 'idle' else 2)) * .35
    if anim in ('idle', 'portrait'):
        k = 1 + .02 * s; P['torso'].scale = (1 - .008 * s, 1 - .008 * s, k); R('torso', 0, .014 * s, 0); R('head', .02 * math.sin(ph * TAU - .6), .035 * math.sin(ph * TAU + .5), 0)
        R('legL'); R('legR'); R('armL', -.08 + .05 * s, .34 + .035 * s, 0); R('armR', -.08 + .05 * s, -.34 - .035 * s, 0); R('hat', 0, .02 * math.sin(ph * TAU - .8), 0)
        for q, e in (('L', -1), ('R', 1)): R('ear' + q, 0, e * .04 * math.sin(ph * TAU - .4), 0)
        R('bag', 0, .05 * s, 0); R('pom', 0, .15 * math.sin(ph * TAU - 1), 0); R('cape', .1 + .04 * s, 0, .02 * s)
        d = abs(ph - .62) * IDLE; shut = .1 if d < 1.05 else .55 if d < 2.05 else 1.
    if anim == 'hug':
        b = (1 - c) / 2; P['mid'].location.z = .95 + .13 * b; k = 1 + .05 * math.sin(ph * TAU - .8); P['torso'].scale = (1 / k ** .5, 1 / k ** .5, k)
        R('head', -.08, .1 * s, 0); R('legL', .1, .16 * b, 0); R('legR', .1, -.16 * b, 0); R('armL', -1.35 - .15 * s, -.35, -.1); R('armR', -1.35 - .15 * s, .35, .1); R('hat', .08 * s, 0, 0); R('bag', 0, .2 * s, 0); R('pom', 0, .4 * s, 0); R('cape', .3, 0, .08 * s)
    if anim == 'roll':
        P['mid'].scale = (.86,) * 3; P['mid'].location.z = .98; R('mid', ph * TAU, 0, 0); R('head', .42, 0, 0); R('legL', -1.15, 0, 0); R('legR', -1.15, 0, 0); R('armL', -1.2, .1, .3); R('armR', -1.2, -.1, -.3); R('hat', .05, 0, 0); R('cape', .15, 0, 0); shut = .1
    R('wL', 0, 0, -.3 + fl); R('wR', 0, 0, .3 - fl)
    if fit_now == 'rain':                                    # keep the staff upright in the hand
        a = P['armR'].rotation_euler; R('staff', -a[0] * .85, -a[1], 0)
    for q in 'LR':
        P['eye' + q].scale = (1 + (1 - shut) * .12, 1, shut)
        for o, on in ((P['eye' + q], not joy), (P['joy' + q], joy)): show(o, on)
    show(P['grin'], anim in ('walk', 'hug', 'portrait'))

def show(o, on):
    for c in o.children: c.hide_render = c.hide_viewport = not on

# ---------- scene and render ----------
def stage():
    bpy.ops.wm.read_factory_settings(use_empty=True); MATS.clear(); sc = bpy.context.scene
    for e in ('BLENDER_EEVEE', 'BLENDER_EEVEE_NEXT'):
        try: sc.render.engine = e; break
        except TypeError: pass
    sc.eevee.taa_render_samples = 24; sc.view_settings.view_transform = 'Standard'; sc.render.film_transparent = True
    try: sc.eevee.use_shadows = False
    except AttributeError: pass
    sc.render.use_persistent_data = True; sc.render.filter_size = 1.1
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.compression = 10
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True
    for n in w.node_tree.nodes:
        if n.type == 'BACKGROUND': n.inputs[0].default_value = (1, 1, 1, 1); n.inputs[1].default_value = .22
    L = bpy.data.lights.new('sun', 'SUN'); L.energy = 2.6; L.angle = .3; o = bpy.data.objects.new('sun', L); sc.collection.objects.link(o); o.rotation_euler = (math.radians(42), math.radians(-24), 0)
    cam = bpy.data.cameras.new('cam'); cam.type = 'ORTHO'; cam.ortho_scale = 2.86; co = bpy.data.objects.new('cam', cam); sc.collection.objects.link(co)
    el = math.radians(11); t = Vector((0, 0, 1.06)); co.location = t + Vector((0, -math.cos(el), math.sin(el))) * 8; co.rotation_euler = (math.pi / 2 - el, 0, 0); sc.camera = co
    return sc

FRAMES = [('idle', i / IDLE, 20) for i in range(IDLE)] + [('walk', i / WALK, y) for y in YAWS for i in range(WALK)] + [('hug', i / HUG, 20) for i in range(HUG)] + [('roll', i / ROLL, 60) for i in range(ROLL)]
for who, fit_now in LOOKS if __name__ == '__main__' else []:
    sc = stage(); P = build(who, fit_now); name = f'{who}-{fit_now}'
    if MODE == 'portrait':
        sc.render.resolution_x, sc.render.resolution_y = FW * 2, FH * 2; pose(P, 'portrait', .2, 20); sc.render.filepath = os.path.join(OUT, f'p-{name}.png'); bpy.ops.render.render(write_still=True)
    elif MODE == 'test':
        sc.render.resolution_x, sc.render.resolution_y = FW, FH
        for i, f in enumerate([('walk', .25, 0), ('walk', .25, 34), ('walk', .0, 66), ('walk', .25, 66), ('walk', .25, 128), ('walk', .25, 180), ('hug', .5, 26), ('roll', .3, 66)]): pose(P, *f); sc.render.filepath = os.path.join(OUT, f't-{name}-{i}.png'); bpy.ops.render.render(write_still=True)
    elif MODE == 'sheet':
        sc.render.resolution_x, sc.render.resolution_y = FW, FH; d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
        for i, f in enumerate(FRAMES): pose(P, *f); sc.render.filepath = os.path.join(d, f'{i:03d}.png'); bpy.ops.render.render(write_still=True)
    elif MODE == 'blend':                                    # keyframed, ready to open and edit
        sc.render.resolution_x, sc.render.resolution_y = FW * 4, FH * 4; sc.render.fps = 42; sc.frame_start, sc.frame_end = 1, WALK
        for i in range(WALK + 1):
            pose(P, 'walk', i / WALK, 34)
            for o in P.values():
                for k in ('location', 'rotation_euler', 'scale'): o.keyframe_insert(k, frame=i + 1)
        sc.frame_set(1); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{name}.blend'), compress=True)
    print('DONE', name, flush=True)
