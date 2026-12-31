"""Weapons, pickups and flying cars of Save Our Sunday: 12 frames each, spinning, tumbling or swaying.

blender -b --factory-startup -P blender/weapons.py -- OUT_DIR sheet [name ...]
"""
import bpy, math, os, sys
from mathutils import Matrix, Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heroes as H, enemies as E
from heroes import ball, lathe, tube, plate, empty, STAR, HEART, TAU
from props import box, leafy

OUT, WANT, N = H.args[0], H.args[2:], 12
def smile(p, y, z, s=1.):
    for e in (-1, 1): ball('#35201f', p, (e * .12 * s, y, z), (.034 * s, .02, .044 * s), line=0); ball('#ff8fa3', p, (e * .22 * s, y + .004, z - .06 * s), (.05 * s, .014, .032 * s), line=0)
    tube('#35201f', p, [(-.05 * s, y - .005, z - .03 * s), (0, y - .008, z - .065 * s), (.05 * s, y - .005, z - .03 * s)], .013 * s, line=0)
def soft(col, p, pts, d, r, loc=(0, 0, 0), line=.03):
    """A flat shape with rounded edges, like a puffy sticker."""
    o = plate(col, p, pts, d, loc, line=line); b = o.modifiers.new('round', 'BEVEL'); b.width = r; b.segments = 4; b.limit_method = 'ANGLE'; b.angle_limit = .5; o.modifiers.move(len(o.modifiers) - 1, 0)
    for f in o.data.polygons: f.use_smooth = True
    return o

def pillow(p):
    ball('#ffc4d8', p, (0, 0, 0), (.82, .3, .6), sq=.62, seg=48)
    for x in (-1, 1):
        for z in (-1, 1): ball('#ff7fa6', p, (x * .74, 0, z * .53), .11)
    for s in (-1, 1):
        for x, z in ((-.42, .24), (.42, .24), (-.44, -.24), (.44, -.24)): plate('#ff9dbb', p, HEART(.09), .02, (x, s * .265, z), line=0)
    smile(p, -.3, .03, 1.15)
def toast(p):
    sh = [(-.5, -.6), (.5, -.6), (.5, .12), (.62, .22), (.66, .42), (.52, .6), (.25, .68), (0, .7), (-.25, .68), (-.52, .6), (-.66, .42), (-.62, .22), (-.5, .12)]
    soft('#c47a35', p, sh, .3, .06); soft('#ffdf9e', p, [(x * .84, z * .84) for x, z in sh], .34, .04, line=0)
    for s in (-1, 1): box('#fff07a', p, (.02, s * .185, .3), (.34, .07, .26), r=.03, line=.016)
    smile(p, -.185, -.12, 1.1)
def yarn(p):
    ball('#ff8a5c', p, (0, 0, 0), .62, seg=44)
    for i in range(9):
        o = empty('w', p); o.rotation_euler = (i * .9, i * 1.7, i * .5); r = .625; tube(['#ffb08a', '#e8683c'][i % 2], o, [(math.cos(a / 24 * TAU) * r, math.sin(a / 24 * TAU) * r, .12 * (i % 3 - 1)) for a in range(25)], .035, line=0)
    tube('#ff8a5c', p, [(.4, -.3, -.4), (.72, -.2, -.5), (.6, -.1, -.78), (.85, 0, -.8)], .045, line=.018)
def susu(p):
    lathe('#ffffff', p, [(0, -.72), (.36, -.72), (.4, -.66), (.4, .12), (.2, .42), (.19, .6), (0, .6)], sy=1); lathe('#5b9be6', p, [(0, .8), (.23, .78), (.25, .72), (.25, .58), (0, .58)], sy=1); lathe('#8cc0f5', p, [(.408, -.5), (.408, -.12)], sy=1, line=0); lathe('#d9ecff', p, [(.408, -.12), (.408, -.04)], sy=1, line=0); plate('#ffffff', p, HEART(.12), .02, (0, -.41, -.31), line=0)
    smile(p, -.41, .08, .85)
def kopi(p):
    lathe('#e8694f', p, [(0, -.5), (.4, -.5), (.44, -.44), (.52, .42), (.46, .44), (.44, .3), (0, .3)], sy=1); lathe('#5a3018', p, [(0, .33), (.455, .33)], sy=1, line=0); tube('#e8694f', p, [(.47, 0, .26), (.8, 0, .24), (.82, 0, -.12), (.46, 0, -.24)], .085); smile(p, -.5, -.02, 1.2)
    ball('#f3dcc0', p, (.05, -.05, .335), (.2, .14, .015), line=0)
def nap(p): soft('#b79bff', p, [(-.52, .62), (.52, .62), (.52, .36), (-.1, -.34), (.54, -.34), (.54, -.62), (-.54, -.62), (-.54, -.36), (.1, .34), (-.52, .34)], .34, .07)
def sapu(p):
    tube('#a5633b', p, [(0, 0, 1.0), (0, 0, .5), (0, 0, -.05)], .055); ball('#ffd042', p, (0, 0, 1.0), .085)
    for i in range(19): a = i * 2.4; r = .3 * math.sqrt(i / 19); tube(['#e8b04a', '#d99a35', '#f3c768'][i % 3], p, [(math.cos(a) * r * .35, math.sin(a) * r * .35, .0), (math.cos(a) * r * .9, math.sin(a) * r * .8, -.45), (math.cos(a) * r * 1.5, math.sin(a) * r * 1.2, -.95)], .05, line=.016)
    lathe('#f0566b', p, [(.12, .1), (.19, .06), (.2, -.08), (.14, -.12)], sy=1)
def kunang(p):
    ball('#4a3a6a', p, (0, 0, .28), (.27, .25, .25)); ball('#ffe14a', p, (0, .02, -.18), (.34, .32, .38)); lathe('#fff7a8', p, [(.345, -.1), (.35, -.2)], loc=(0, .02, 0), sy=.95, line=0); smile(p, -.3, -.12, 1.0)
    for e, k in ((-1, 'wl'), (1, 'wr')): w = E.part(k, p, (e * .12, .12, .28)); ball('#e4f6ff', w, (e * .38, 0, .1), (.42, .05, .2), rot=(0, -e * .4, 0), line=.022); tube('#4a3a6a', p, [(e * .08, -.05, .5), (e * .16, -.08, .7)], .022, line=.01); ball('#ffe14a', p, (e * .17, -.08, .73), .05, line=.012)
def gem(a, b):
    def f(p): soft(b, p, STAR(.86), .34, .1); soft(a, p, STAR(.56), .42, .07, line=0)
    return f
def coin(p):
    o = E.disc('d', p, (0, 0, 0)); lathe('#ffc83d', o, [(0, -.12), (.62, -.12), (.68, -.06), (.68, .06), (.62, .12), (0, .12)], sy=1, seg=56); lathe('#e39b1c', o, [(.5, .125), (.55, .125)], sy=1, seg=56, line=0); lathe('#e39b1c', o, [(.5, -.125), (.55, -.125)], sy=1, seg=56, line=0)
    for s in (-1, 1): plate('#e39b1c', p, HEART(.27), .06, (0, s * .12, .02), line=0)
def basket(p):
    lathe('#ffc23d', p, [(0, -.62), (.5, -.62), (.68, .02), (.74, .06), (.74, .16), (.6, .16), (0, .05)], sy=.8)
    for i in range(2): lathe('#d9912a', p, [(.56 + i * .07, -.42 + i * .22), (.575 + i * .07, -.36 + i * .22)], sy=.8, line=0)
    tube('#d99a2b', p, [(-.66, 0, .1), (-.5, 0, .7), (0, 0, .92), (.5, 0, .7), (.66, 0, .1)], .06)
    for x, y, r, c in ((-.32, 0, .27, '#f0566b'), (.08, -.12, .3, '#8bc34f'), (.4, .05, .25, '#ff8a5c'), (.05, .25, .28, '#b07fe0')): ball(c, p, (x, y, .24), r)
    plate('#ff6b8e', p, HEART(.2), .04, (0, -.56, -.25), line=.018)
def cookie(p):
    ball('#d99548', p, (0, 0, 0), (.66, .2, .64), sq=.8); ball('#f6c985', p, (0, -.03, 0), (.58, .2, .56), sq=.8, line=0)
    for x, z in ((-.32, .3), (.3, .34), (-.4, -.16), (.4, -.2), (.02, -.42), (.02, .44)): ball('#6b3a1c', p, (x, -.2, z), (.1, .07, .09), line=0)
    smile(p, -.235, .04, 1.1)
def magnet(p):
    tube('#f0465f', p, [(-.42, 0, -.3), (-.42, 0, .15), (-.28, 0, .5), (0, 0, .62), (.28, 0, .5), (.42, 0, .15), (.42, 0, -.3)], .2)
    for e in (-1, 1): lathe('#eef4ff', p, [(0, -.62), (.21, -.62), (.215, -.3), (0, -.3)], loc=(e * .42, 0, 0), sy=1)
def kentongan(p):
    lathe('#c98a4a', p, [(0, -.72), (.34, -.72), (.4, -.6), (.42, .1), (.36, .66), (0, .7)], sy=1); box('#4a2a1a', p, (0, -.4, 0), (.16, .08, .85), r=.04, line=0)
    for z in (.42, -.48): lathe('#a06a32', p, [(.415, z), (.42, z + .08)], sy=1, line=0)
    k = E.part('stick', p, (.62, -.1, .2)); tube('#a5633b', k, [(.28, 0, .5), (0, 0, 0)], .05); ball('#ffd042', k, (0, 0, 0), .13)
def esteh(p):
    lathe('#e8923c', p, [(0, -.68), (.36, -.68), (.4, -.62), (.52, .5), (.46, .5), (0, .4)], sy=1); lathe('#fff3dc', p, [(.5, .44), (.54, .5), (.5, .54), (.46, .5)], sy=1, line=.018); tube('#f0566b', p, [(.05, 0, .3), (.2, 0, .8), (.42, 0, 1.0)], .055)
    for x, y, z, a in ((-.18, -.2, .46, .3), (.16, -.24, .44, -.4), (0, .15, .48, .2)): box('#e4f8ff', p, (x, y, z), (.27, .27, .27), r=.05, rot=(.3, a, a), line=.018)
    smile(p, -.47, -.1, 1.15)
def sambal(p):
    lathe('#8d8d9c', p, [(0, -.42), (.42, -.42), (.5, -.34), (.8, .06), (.8, .16), (.7, .16), (0, .02)], sy=.86); lathe('#e8354d', p, [(0, .12), (.69, .12)], sy=.86, line=0)
    for i in range(8): a = i * 2.4; ball('#ffe07a', p, (math.cos(a) * .4 * (i % 3 + 1) / 3, math.sin(a) * .34 * (i % 3 + 1) / 3 - .05, .135), (.045, .035, .02), line=0)
    tube('#6b6b78', p, [(.1, -.1, .2), (.62, -.1, .72)], .1); tube('#f0465f', p, [(-.5, -.1, .2), (-.38, -.12, .52), (-.12, -.12, .66)], .1, taper=lambda q: 1 - .75 * q); ball('#58a34a', p, (-.52, -.1, .17), .08, line=.018)
def payung(p):
    V = []; F = []; S, R = 32, 8
    for i in range(R + 1):
        t = i / R * 1.35
        for j in range(S): a = TAU * j / S; r = math.sin(t) * .86; V.append((math.cos(a) * r, math.sin(a) * r, math.cos(t) * .72 - .05 - .06 * abs(math.sin(a * 4)) * (i == R)))
    cs = ['#4cc3e8', '#eafaff']
    for q in range(8):
        f = [(i * S + j, i * S + (j + 1) % S, (i + 1) * S + (j + 1) % S, (i + 1) * S + j) for i in range(R) for j in range(q * 4, q * 4 + 4)]; H.obj('p', V, f, cs[q % 2], p, line=.03)
    tube('#a5633b', p, [(0, 0, .75), (0, 0, -.4), (.03, 0, -.68), (.2, 0, -.72), (.24, 0, -.55)], .045)
def plateX(p): lathe('#eef4ff', p, [(0, -.08), (.36, -.08), (.68, .06), (.7, .1), (.64, .11), (.44, .0), (0, .0)], sy=1, seg=48); lathe('#8cc0f5', p, [(.5, .035), (.58, .075)], sy=1, seg=48, line=0)
def car(col, dk): return lambda p: E.car(p, (0, 0, -.42), 1.02, col, dk)

# name: (maker, half size of the frame, motion, size of a frame in the game)
W = {'pillow': (pillow, 1.12, 'tumble', 84), 'toast': (toast, .98, 'tumble', 56), 'yarn': (yarn, .98, 'roll', 56), 'susu': (susu, .98, 'tumble', 60), 'kopi': (kopi, .98, 'tumble', 56), 'nap': (nap, .92, 'sway', 62), 'sapu': (sapu, 1.2, 'turn', 80), 'kunang': (kunang, 1.12, 'fly', 66),
     'gem1': (gem('#fff3b0', '#ffc02e'), 1.0, 'turn', 25), 'gem2': (gem('#dff9ff', '#3fbfe8'), 1.0, 'turn', 33), 'gem3': (gem('#ffe3ec', '#ff4f86'), 1.0, 'turn', 45), 'btn': (coin, .8, 'turn', 32), 'basket': (basket, 1.05, 'sway', 76), 'cookie': (cookie, .8, 'sway', 46),
     'pw_mag': (magnet, .92, 'sway', 60), 'pw_bom': (kentongan, 1.0, 'sway', 62), 'pw_es': (esteh, 1.1, 'sway', 66), 'pw_sambal': (sambal, 1.0, 'sway', 64), 'pw_payung': (payung, .98, 'turn', 64), 'disc': (plateX, .8, 'tumble', 56), 'car': (car('#f0566b', '#c23a52'), 1.02, 'drive', 104), 'car2': (car('#6fb3ee', '#4c8bc7'), 1.02, 'drive', 104)}

if __name__ == '__main__':
    for name in WANT or W:
        make, half, motion, size = W[name]; sc = H.stage(); E.P.clear(); root = E.part('root', None); body = E.part('body', root); make(body); px = min(200, max(80, round(size * 2.5)))
        sc.render.resolution_x = sc.render.resolution_y = px; cam = sc.camera; cam.data.ortho_scale = half * 2; el = math.radians(14); cam.location = (0, -math.cos(el) * 8, math.sin(el) * 8); cam.rotation_euler = (math.pi / 2 - el, 0, 0)
        d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True); body.rotation_mode = 'QUATERNION'
        for i in range(N):
            a = i / N * TAU; ax, an = {'tumble': ((1, .25, .35), a), 'roll': ((1, .15, 0), a), 'turn': ((0, 0, 1), a), 'sway': ((0, 0, 1), .5 * math.sin(a)), 'fly': ((0, 0, 1), .3 * math.sin(a)), 'drive': ((0, 1, 0), .035 * math.sin(a * 2))}[motion]
            body.rotation_quaternion = Matrix.Rotation(an, 4, Vector(ax).normalized()).to_quaternion(); body.location.z = .05 * math.sin(a) if motion in ('sway', 'fly') else .03 * abs(math.sin(a * 2)) if motion == 'drive' else 0
            for k, e in (('wl', -1), ('wr', 1)):
                if k in E.P: E.P[k].rotation_euler = (0, e * .75 * math.sin(a * 3), e * .2)
            if 'stick' in E.P: E.P['stick'].location.x = .62 - .12 * max(0, math.sin(a * 2))
            sc.render.filepath = os.path.join(d, f'{i:02d}.png'); bpy.ops.render.render(write_still=True)
        print('DONE', name, flush=True)
