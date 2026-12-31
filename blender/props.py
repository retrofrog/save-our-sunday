"""Furniture, street props and work-themed enemies for Save Our Sunday, in the same style as heroes.py.

blender -b --factory-startup -P blender/props.py -- OUT_DIR [name ...]
"""
import bpy, bmesh, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heroes as H
from heroes import ball, lathe, tube, plate, empty, obj, STAR, HEART

PPU = 130                              # pixels per Blender unit
OUT = H.args[0]; WANT = H.args[1:]

def box(col, par, loc, size, r=.05, rot=(0, 0, 0), line=.034):
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1)
    for v in b.verts: v.co = Vector((v.co.x * size[0], v.co.y * size[1], v.co.z * size[2]))
    r = min(r, min(size) * .45); bmesh.ops.bevel(b, geom=b.edges[:], offset=r, segments=3, profile=.5, affect='EDGES')
    b.verts.ensure_lookup_table(); b.verts.index_update()
    V = [tuple(v.co) for v in b.verts]; F = [tuple(v.index for v in f.verts) for f in b.faces]; b.free()
    o = obj('box', V, F, col, par, loc, rot, line)
    m = o.modifiers.new('n', 'WEIGHTED_NORMAL'); o.modifiers.move(len(o.modifiers) - 1, 0); return o

def grump(p, y, z, s=1., x=0., gap=.17):
    """Cross little face on a front at depth y."""
    for e in (-1, 1):
        X = x + e * gap * s
        ball('#35201f', p, (X, y, z), (.052 * s, .03, .068 * s), line=0); ball('#ffffff', p, (X - .016 * s, y - .026, z + .024 * s), (.016 * s, .01, .019 * s), line=0)
        tube('#35201f', p, [(X + e * .09 * s, y - .015, z + .155 * s), (X, y - .015, z + .125 * s), (X - e * .075 * s, y - .015, z + .075 * s)], .021 * s, line=0)
        ball('#ff8fa3', p, (X + e * .11 * s, y + .006, z - .1 * s), (.07 * s, .02, .045 * s), line=0)
    tube('#35201f', p, [(x - .06 * s, y - .012, z - .16 * s), (x, y - .014, z - .115 * s), (x + .06 * s, y - .012, z - .16 * s)], .018 * s, line=0)

def feet(p, gap, col, s=1.):
    for e in (-1, 1): ball(col, p, (e * gap, -.04, .07 * s), (.13 * s, .16 * s, .08 * s))

def lines(p, y, z0, n, w, col='#9fb4d6', x=0, dz=.1):
    for i in range(n): box(col, p, (x - (w * .12 if i == n - 1 else 0), y, z0 - i * dz), (w * (.72 if i == n - 1 else 1), .012, .034), r=.01, line=0)

def leafy(p, base, n, R, L, cols, up=1.):
    for i in range(n):
        a = i * 2.4; q = .35 + .65 * (i % 5) / 4; v = Vector((math.cos(a) * R * q, math.sin(a) * R * q * .8, L * (1.1 - q * .55) * up)); b = Vector(base)
        tube('#4f8f45', p, [tuple(b), tuple(b + v * .5 + Vector((0, 0, .06))), tuple(b + v)], .02, line=.01)
        ball(cols[i % len(cols)], p, tuple(b + v), (.2, .035, .27), rot=(math.sin(a) * -.5, math.cos(a) * .8, 0), line=.024)

def pot(p, loc, r, h, col, rim):
    x, y, z = loc; lathe(col, p, [(0, 0), (r * .72, 0), (r * .95, h * .8), (0, h * .8)], loc=loc, sy=1); lathe(rim, p, [(r * .8, h * .72), (r * 1.08, h * .72), (r * 1.08, h), (r * .85, h), (r * .82, h * .85), (0, h * .85)], loc=loc, sy=1)

# ---------- office ----------
def meja(p):
    box('#d79a5e', p, (0, 0, 1.0), (3.1, 1.35, .13), r=.05)
    for e in (-1, 1): box('#b87a45', p, (e * 1.38, .05, .47), (.16, 1.15, .94), r=.03)
    box('#c98a50', p, (0, .5, .6), (2.7, .08, .6), r=.02); box('#f4efe4', p, (.98, -.05, .52), (.62, 1.1, .82), r=.04)
    for i in range(3): box('#ddd5c5', p, (.98, -.62, .8 - i * .27), (.52, .04, .22), r=.02, line=.016); ball('#8a93a8', p, (.98, -.66, .8 - i * .27), (.07, .03, .025), line=0)
    box('#4a5170', p, (-.25, .25, 1.12), (.55, .34, .05), r=.02); box('#4a5170', p, (-.25, .3, 1.3), (.1, .08, .35), r=.02)
    box('#39406b', p, (-.25, .22, 1.78), (1.35, .1, .85), r=.05); box('#8fd0f0', p, (-.25, .162, 1.79), (1.2, .02, .7), r=.02, line=0)
    for i, (h, c) in enumerate(((.18, '#ffd166'), (.3, '#ff8b6b'), (.42, '#6fcf97'))): box(c, p, (.02 + i * .14, .148, 1.52 + h / 2), (.1, .012, h), r=.01, line=0)
    lines(p, .148, 1.98, 3, .42, '#ffffff', x=-.58)
    box('#e8ecf5', p, (-.3, -.32, 1.09), (.95, .32, .05), r=.02); box('#b9c3d8', p, (-.3, -.32, 1.12), (.84, .23, .02), r=.01, line=0); ball('#e8ecf5', p, (.38, -.32, 1.1), (.08, .12, .05), line=.02)
    lathe('#ff6b5e', p, [(0, 0), (.12, 0), (.13, .24), (.1, .24), (.1, .2), (0, .2)], loc=(-1.15, -.25, 1.07), sy=1, line=.022)
    for i in range(5): box('#ffffff' if i % 2 else '#eef1fb', p, (.98, .05, 1.1 + i * .055), (.6, .75, .05), r=.01, rot=(0, 0, (i * 37 % 7 - 3) * .035), line=.018)
def lemari(p):
    box('#8fa3c4', p, (0, 0, .95), (1.15, .85, 1.85), r=.05)
    for i in range(3):
        z = 1.55 - i * .58; box('#a9bad6', p, (0, -.42, z), (1.0, .06, .5), r=.03, line=.02); box('#5a6b8a', p, (0, -.47, z + .08), (.34, .05, .06), r=.02, line=.014); box('#fff3dc', p, (0, -.46, z - .09), (.3, .02, .11), r=.01, line=.01)
    pot(p, (.18, 0, 1.88), .24, .3, '#ff8b6b', '#ffb199'); leafy(p, (.18, 0, 2.15), 9, .34, .5, ['#6fbf5e', '#4fa04a', '#8fd05e'])
    for i in range(3): box(['#f0566b', '#ffd042', '#6fb3ee'][i], p, (-.42 + i * .13, 0, 2.12), (.11, .5, .5), r=.02, rot=(0, .06 * i, 0), line=.02)
def dispenser(p):
    box('#eef3fb', p, (0, 0, .85), (.85, .8, 1.65), r=.08); box('#c5d2e8', p, (0, -.4, 1.18), (.62, .05, .42), r=.03, line=.018)
    for e, c in ((-1, '#f0566b'), (1, '#4f9fe0')): box(c, p, (e * .14, -.46, 1.27), (.13, .1, .1), r=.03, line=.016)
    box('#8fa3c4', p, (0, -.44, .98), (.56, .14, .05), r=.02, line=.016)
    lathe('#8fd6f5', p, [(0, 0), (.16, 0), (.2, .1), (.34, .2), (.35, .42), (.33, .46), (.35, .5), (.35, .78), (.28, .88), (0, .9)], loc=(0, 0, 1.68), sy=1); lathe('#d9f5ff', p, [(.352, .55), (.354, .72)], loc=(0, 0, 1.68), sy=1, line=0)
def tanaman(p):
    pot(p, (0, 0, 0), .42, .6, '#f7f0e0', '#ffffff'); tube('#8a5a3c', p, [(0, 0, .5), (.04, 0, 1.0), (-.03, 0, 1.5)], .06)
    leafy(p, (0, 0, 1.0), 17, .85, 1.0, ['#4fa04a', '#6fbf5e', '#3a8a4a', '#8fd05e'], 1.05)
def kertas(p):
    for i, (x, y, a) in enumerate(((-.42, .1, .3), (.25, .22, -.4), (.05, -.3, .9), (.55, -.2, .1))):
        o = empty('k', p, (x, y, .02 + i * .012)); o.rotation_euler = (0, 0, a); box('#ffffff', o, (0, 0, 0), (.5, .66, .018), r=.005, line=.016)
        for k in range(4): box('#9fb4d6', o, (-.03, .2 - k * .12, .014), (.34, .035, .01), r=.003, line=0)
        if i == 2: box('#f0566b', o, (.1, -.2, .016), (.13, .13, .01), r=.003, line=0)
def kursi(p):
    for i in range(5): a = i / 5 * math.tau; tube('#39406b', p, [(0, 0, .16), (math.cos(a) * .42, math.sin(a) * .42, .08)], .045); ball('#39406b', p, (math.cos(a) * .42, math.sin(a) * .42, .06), .07)
    tube('#8a93a8', p, [(0, 0, .15), (0, 0, .5)], .06); box('#4f86d8', p, (0, 0, .58), (.85, .8, .18), r=.08); box('#4f86d8', p, (0, .4, 1.15), (.8, .16, .85), r=.08, rot=(-.12, 0, 0)); box('#6fa0ea', p, (0, .3, 1.17), (.56, .06, .58), r=.03, rot=(-.12, 0, 0), line=0)
def kardus(p):
    box('#d9a566', p, (0, 0, .36), (.95, .8, .7), r=.02); box('#eecb94', p, (0, -.405, .36), (.16, .02, .7), r=.004, line=0); box('#eecb94', p, (0, 0, .715), (.16, .8, .02), r=.004, line=0)
    box('#c48b4c', p, (.12, .02, .95), (.62, .55, .44), r=.02, rot=(0, 0, .25)); plate('#a8703a', p, HEART(.1), .015, (-.28, -.41, .28), line=0)
def potkecil(p):
    pot(p, (0, 0, 0), .28, .4, '#6fb3ee', '#a6d3fa'); leafy(p, (0, 0, .35), 10, .42, .55, ['#6fbf5e', '#8fd05e', '#4fa04a'])
def mesinkopi(p):
    box('#8a4f3a', p, (0, .05, 1.1), (1.25, .95, 2.15), r=.08); box('#ffe9c9', p, (0, -.43, 1.72), (1.02, .05, .6), r=.04, line=.022); box('#3b2a33', p, (0, -.42, .85), (.8, .06, .66), r=.04, line=.022)
    lathe('#ffffff', p, [(0, 0), (.13, 0), (.17, .26), (.13, .26), (.12, .2), (0, .2)], loc=(0, -.5, .56), sy=.8, line=.022); tube('#cfd6ea', p, [(0, -.44, 1.12), (0, -.5, 1.05), (0, -.5, .98)], .05, line=.016)
    plate('#8a4f3a', p, HEART(.17), .02, (-.24, -.47, 1.72), line=0)
    for i, c in enumerate(('#6fcf6a', '#ffd042', '#f0566b')): ball(c, p, (.16 + i * .15, -.465, 1.72), (.05, .03, .05), line=.012)
    box('#a8674e', p, (0, .05, 2.24), (1.35, 1.02, .14), r=.05)

# ---------- city ----------
def pohonkota(p):
    box('#b8aea6', p, (0, 0, .13), (1.35, 1.1, .26), r=.05); box('#6b4a35', p, (0, 0, .25), (1.1, .85, .06), r=.02, line=0); tube('#8a5a3c', p, [(0, 0, .2), (.05, 0, .9), (0, 0, 1.7)], .15)
    for x, y, z, r, c in ((-.52, .1, 1.85, .55, '#4f9d55'), (.55, .1, 1.9, .55, '#4f9d55'), (0, .15, 2.45, .62, '#5fb060'), (0, -.28, 2.0, .62, '#6fbf66'), (-.3, -.3, 2.35, .4, '#86d077')): ball(c, p, (x, y, z), (r, r * .85, r * .88))
    for x, z in ((-.35, 1.85), (.3, 2.2), (.62, 1.8), (-.1, 2.6)): ball('#ffd042', p, (x, -.85 if abs(x) < .5 else -.5, z), .055, line=.014)
def lampu(p):
    lathe('#39406b', p, [(0, .0), (.24, .0), (.24, .1), (.13, .24), (0, .24)], sy=1); tube('#39406b', p, [(0, 0, .2), (0, 0, 2.6)], .065); tube('#39406b', p, [(0, 0, 2.55), (.1, 0, 2.95), (.5, 0, 3.0)], .055)
    lathe('#4a5170', p, [(0, .16), (.12, .14), (.27, 0), (0, 0)], loc=(.52, 0, 2.82), sy=1); ball('#fff0a8', p, (.52, 0, 2.79), (.19, .19, .11), line=.02); box('#ff6b5e', p, (-.02, -.08, 1.75), (.62, .05, .42), r=.03, line=.024); lines(p, -.115, 1.83, 2, .4, '#ffffff', dz=.14)
def motor(p):
    for x in (-.72, .72): o = empty('w', p, (x, 0, .32)); o.rotation_euler = (math.pi / 2, 0, 0); lathe('#3b3048', o, [(.2, -.08), (.32, -.08), (.34, 0), (.32, .08), (.2, .08), (.2, -.08)], sy=1); lathe('#cfd6ea', o, [(0, -.05), (.17, -.05), (.17, .05), (0, .05)], sy=1, line=.014)
    box('#3fa45f', p, (-.35, 0, .62), (.95, .36, .32), r=.12); box('#3fa45f', p, (.1, 0, .42), (.6, .34, .12), r=.05); box('#54c07a', p, (.55, 0, .72), (.2, .4, .66), r=.08, rot=(0, -.25, 0)); box('#3b3048', p, (-.32, 0, .84), (.85, .34, .13), r=.06)
    tube('#5a6072', p, [(.5, 0, .95), (.42, 0, 1.25)], .045); tube('#3b3048', p, [(.36, -.34, 1.25), (.42, 0, 1.28), (.36, .34, 1.25)], .04); ball('#fff0a8', p, (.66, -.02, 1.02), (.1, .12, .1), line=.018)
    box('#f7f0e0', p, (-.72, 0, 1.1), (.52, .5, .44), r=.05); box('#3fa45f', p, (-.72, -.255, 1.1), (.34, .02, .16), r=.01, line=0)
def cone(p):
    box('#ff8a3c', p, (0, 0, .05), (.62, .62, .09), r=.03); lathe('#ff8a3c', p, [(.24, .08), (.06, .82), (0, .84)], sy=1); lathe('#ffffff', p, [(.2, .3), (.152, .48)], sy=1, line=0)
def bangku(p):
    for i in range(3): box('#c98a50', p, (0, -.22 + i * .2, .5), (1.75, .16, .08), r=.02, line=.024)
    for i in range(2): box('#c98a50', p, (0, .3, .75 + i * .22), (1.75, .08, .16), r=.02, line=.024)
    for e in (-1, 1): box('#39406b', p, (e * .68, 0, .25), (.09, .5, .48), r=.02); box('#39406b', p, (e * .68, .34, .72), (.09, .07, .65), r=.02)
def potbunga(p):
    box('#b8aea6', p, (0, 0, .2), (1.25, .55, .4), r=.04); box('#6b4a35', p, (0, 0, .39), (1.08, .4, .05), r=.01, line=0)
    for i in range(9): x = -.48 + i * .12; ball('#5fb060', p, (x, .04 * (i % 3 - 1), .48), (.13, .12, .13), line=.02);
    for i in range(6): x = -.45 + i * .18; ball(['#ff8fb0', '#ffd042', '#ffffff'][i % 3], p, (x, -.1, .6 + .05 * (i % 2)), (.09, .06, .09), line=.018); ball('#ffb000' if i % 3 != 1 else '#ff8a3c', p, (x, -.16, .6 + .05 * (i % 2)), .03, line=0)
def gerobak(p):
    for x in (-.55, .62): o = empty('w', p, (x, -.42, .28)); o.rotation_euler = (math.pi / 2, 0, 0); lathe('#3b3048', o, [(.17, -.05), (.28, -.05), (.28, .05), (.17, .05), (.17, -.05)], sy=1, line=.02); lathe('#ffd042', o, [(0, -.03), (.16, -.03), (.16, .03), (0, .03)], sy=1, line=.012)
    box('#4f9fe0', p, (0, 0, .78), (1.95, .85, .7), r=.05); box('#ffffff', p, (0, -.43, .8), (1.5, .03, .42), r=.02, line=.016); box('#e8ecf5', p, (0, 0, 1.17), (2.1, .98, .09), r=.03)
    for i in range(4): ball('#c98d6a', p, (-.5 + i * .22, -.46, .8), (.1, .04, .1), line=.014)
    plate('#f0566b', p, HEART(.12), .02, (.5, -.46, .8), line=0)
    for x in (-.88, .88): tube('#8a5a3c', p, [(x, .3, 1.2), (x, .3, 2.1)], .045, line=.02); tube('#8a5a3c', p, [(x, -.35, 1.2), (x, -.35, 2.0)], .045, line=.02)
    for i in range(8): box('#f0566b' if i % 2 else '#fff3dc', p, (-.96 + i * .275, -.02, 2.1), (.277, 1.35, .09), r=.02, rot=(.12, 0, 0), line=.026)
    lathe('#b9c6d8', p, [(0, 0), (.33, 0), (.36, .34), (.38, .36), (.3, .36), (.3, .3), (0, .3)], loc=(-.35, -.05, 1.2), sy=1);
    for x, y in ((-.45, -.1), (-.25, -.05), (-.36, .1)): ball('#d9a07c', p, (x, y, 1.52), .1, line=.018)
    lathe('#ffffff', p, [(0, 0), (.1, 0), (.2, .16), (.16, .16), (0, .1)], loc=(.45, -.2, 1.22), sy=1, line=.022)
def kucing(p):
    c, d = '#ffb866', '#e8924a'; feet(p, .22, c, 1.05); ball(c, p, (0, .05, .42), (.4, .36, .36)); ball('#fff3dc', p, (0, -.24, .38), (.22, .1, .22), line=0); ball(c, p, (0, -.05, .98), (.52, .42, .4), sq=.85)
    for e in (-1, 1): plate(c, p, [(-.15, -.05), (.15, -.05), (e * .06, .27)], .12, (e * .32, -.03, 1.27)); ball('#35201f', p, (e * .2, -.455, .98), (.05, .03, .065), line=0); ball('#fff', p, (e * .2 - .015, -.48, 1.0), .016, line=0); ball('#ff9d8a', p, (e * .33, -.4, .87), (.075, .03, .05), line=0); tube(d, p, [(e * .5, -.12, 1.05), (e * .4, -.32, 1.03)], .025, line=0)
    for x in (-.1, 0, .1): tube(d, p, [(x, -.3, 1.31), (x, -.36, 1.2)], .025, line=0)
    ball('#ff8a8a', p, (0, -.475, .9), (.035, .025, .025), line=0); tube('#35201f', p, [(-.06, -.465, .85), (0, -.475, .875), (.06, -.465, .85)], .014, line=0); tube(d, p, [(.3, .3, .3), (.62, .3, .45), (.62, .3, .85)], .08); box('#f0566b', p, (0, -.13, .66), (.5, .42, .08), r=.03, line=.018)

# ---------- enemies ----------
def laporan(p):
    feet(p, .24, '#8a93b8')
    for i in range(4): box(['#e6ebf7', '#ffffff'][i % 2], p, ((i % 2) * .03 - .015, .2 - i * .1, .82), (1.02, .1, 1.3), r=.03, rot=(0, (i - 1.5) * .018, 0), line=.03)
    box('#39406b', p, (0, .02, 1.5), (.42, .5, .16), r=.03); tube('#8a93a8', p, [(-.13, -.16, 1.56), (-.13, -.18, 1.72), (.13, -.18, 1.72), (.13, -.16, 1.56)], .025, line=.014)
    for i, (h, c) in enumerate(((.1, '#6fb3ee'), (.17, '#ffd166'), (.25, '#ff8b6b'))): box(c, p, (.17 + i * .11, -.165, 1.09 + h / 2), (.085, .012, h), r=.01, line=0)
    lines(p, -.165, 1.32, 3, .38, x=-.22); grump(p, -.17, .74, 1.25); lines(p, -.165, .33, 1, .8)
def revisi(p):
    feet(p, .22, '#c9584f'); box('#fff6e0', p, (0, 0, .8), (.98, .14, 1.25), r=.04, rot=(0, .05, 0)); lines(p, -.078, 1.28, 2, .62)
    tube('#f0364f', p, [(-.36, -.09, 1.02), (-.1, -.09, 1.12), (.12, -.09, 1.0), (.38, -.09, 1.12)], .028, line=0); grump(p, -.08, .7, 1.2); tube('#f0364f', p, [(-.33, -.09, .34), (.0, -.09, .39), (.34, -.09, .33)], .026, line=0)
    o = empty('pen', p, (.6, -.12, .85)); o.rotation_euler = (0, .35, 0); lathe('#f0364f', o, [(0, -.45), (.075, -.28), (.075, .38), (0, .38)], sy=1, line=.024); lathe('#fff3dc', o, [(0, -.455), (.078, -.28), (.078, -.24)], sy=1, line=0); lathe('#8a93a8', o, [(.08, .22), (.08, .3)], sy=1, line=0)
def printer(p):
    feet(p, .38, '#5a6072', 1.1); box('#dfe6f2', p, (0, 0, .62), (1.4, .85, .8), r=.09); box('#8a93a8', p, (0, .02, 1.05), (1.25, .7, .12), r=.05)
    box('#ffffff', p, (0, .25, 1.38), (.85, .05, .7), r=.01, rot=(-.22, 0, 0), line=.024); lines(p, .16, 1.5, 2, .5); box('#4a5170', p, (0, -.42, .36), (1.0, .06, .15), r=.03, line=.018)
    box('#ffffff', p, (.06, -.6, .28), (.72, .42, .03), r=.005, rot=(.35, .05, 0), line=.02); grump(p, -.435, .74, 1.25); ball('#ff3d5a', p, (.55, -.4, .92), (.055, .04, .055), line=.014); ball('#6fcf6a', p, (.4, -.41, .92), (.04, .03, .04), line=.012)
def keranjang(p):
    lathe('#f3b35c', p, [(0, .04), (.5, .04), (.62, .72), (.68, .76), (.68, .84), (.58, .84), (.56, .74), (0, .7)], sy=.82)
    for z in (.2, .38, .56): lathe('#d9913a', p, [(.545 + z * .13, z), (.55 + z * .13, z + .035)], sy=.82, line=0)
    for x, y, z, r, c in ((-.32, .05, .92, .3, '#6fb3ee'), (.3, .1, .95, .32, '#ff8fb0'), (0, -.12, .98, .3, '#fff3dc'), (.02, .12, 1.2, .28, '#8bd6c0'), (-.45, -.1, .86, .18, '#ffd042')): ball(c, p, (x, y, z), (r, r * .9, r * .75))
    tube('#ffffff', p, [(.42, -.35, .95), (.58, -.47, .8), (.55, -.5, .58), (.66, -.52, .5)], .095); tube('#ff8b6b', p, [(.4, -.33, .98), (.46, -.38, .93)], .102, line=0)
    grump(p, -.485, .45, 1.2)
def laptop(p):
    feet(p, .32, '#4a5170', .9); box('#b9c3d8', p, (0, -.18, .2), (1.35, .75, .11), r=.04); box('#5a6a8c', p, (0, -.2, .262), (1.1, .42, .02), r=.01, line=0)
    for i in range(3): box('#dfe6f2', p, (0, -.07 - i * .12, .278), (1.02, .07, .015), r=.004, line=0)
    s = empty('scr', p, (0, .2, .25)); s.rotation_euler = (-.12, 0, 0); box('#8a96b3', s, (0, 0, .5), (1.4, .1, .98), r=.06); box('#4fb0e8', s, (0, -.055, .5), (1.22, .02, .8), r=.02, line=0); grump(s, -.075, .48, 1.4)
    for x, z in ((-.4, 1.5), (.05, 1.62), (.42, 1.48)): ball('#f0f4fb', p, (x, .2, z), (.15, .11, .12), line=.022)
def chat(p):
    ball('#6fd08a', p, (0, 0, .62), (.56, .3, .43), sq=.72); plate('#6fd08a', p, [(-.36, .4), (-.06, .3), (-.42, .02)], .2, (0, 0, 0)); ball('#6fd08a', p, (-.17, -.02, .42), (.2, .24, .12), line=0); grump(p, -.3, .62, 1.15)
    ball('#f0364f', p, (.48, -.14, .98), (.19, .13, .19), line=.026); box('#ffffff', p, (.48, -.275, 1.02), (.045, .03, .14), r=.015, line=0); ball('#ffffff', p, (.48, -.275, .9), .026, line=0)

# name: (maker, width, height, distance from the ground point to the bottom edge, camera elevation)
PROPS = {
    'meja': (meja, 3.5, 2.95, .85, 24), 'lemari': (lemari, 1.9, 3.55, .5, 20), 'dispenser': (dispenser, 1.3, 3.1, .45, 20), 'tanaman': (tanaman, 2.4, 2.75, .45, 18),
    'kertas': (kertas, 1.9, 1.3, .6, 40), 'kursi': (kursi, 1.4, 2.4, .45, 22), 'kardus': (kardus, 1.4, 2.0, .45, 24), 'potkecil': (potkecil, 1.4, 1.5, .3, 20), 'mesinkopi': (mesinkopi, 1.7, 3.1, .5, 16),
    'pohonkota': (pohonkota, 2.5, 3.65, .55, 18), 'lampu': (lampu, 2.0, 3.45, .3, 14), 'motor': (motor, 2.4, 1.85, .35, 16), 'cone': (cone, .95, 1.2, .3, 20), 'bangku': (bangku, 2.1, 1.55, .35, 22), 'potbunga': (potbunga, 1.55, 1.1, .3, 20), 'gerobak': (gerobak, 2.6, 3.1, .6, 16), 'kucing': (kucing, 1.6, 1.95, .22, 10),
    'laporan': (laporan, 1.45, 2.0, .15, 9), 'revisi': (revisi, 1.75, 1.75, .15, 9), 'printer': (printer, 1.75, 2.35, .3, 12), 'keranjang': (keranjang, 1.7, 1.75, .2, 12), 'laptop': (laptop, 1.65, 2.3, .3, 11), 'chat': (chat, 1.55, 1.4, .1, 6)}

for name in WANT or PROPS:
    make, w, h, b, el = PROPS[name]; sc = H.stage(); root = empty('root', None); make(root); e = math.radians(el)
    sc.render.resolution_x, sc.render.resolution_y = round(w * PPU), round(h * PPU); cam = sc.camera; cam.data.ortho_scale = max(w, h)
    t = Vector((0, math.sin(e), math.cos(e))) * (h / 2 - b); cam.location = t + Vector((0, -math.cos(e), math.sin(e))) * 12; cam.rotation_euler = (math.pi / 2 - e, 0, 0)
    sc.render.filepath = os.path.join(OUT, f'x-{name}.png'); bpy.ops.render.render(write_still=True); print('DONE', name, flush=True)
