"""Every enemy and boss of Save Our Sunday, animated: 12 walking frames, then the attack frames.

blender -b --factory-startup -P blender/enemies.py -- OUT_DIR MODE [name ...]
MODE: test (a few poses), sheet (every frame)
"""
import bpy, math, os, sys
from mathutils import Vector
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import heroes as H, props as X
from heroes import ball, lathe, tube, plate, empty, HEART, TAU
from props import box, lines, leafy

OUT, MODE, WANT = H.args[0], H.args[1], H.args[2:]
WALK, HIT, BOSSHIT = 12, 6, 8
P = {}                                 # the moving parts of the current model

def part(name, par, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = P[name] = empty(name, par, loc); o.rotation_euler = rot; return o
def feet(p, gap, col, s=1.):
    for e, k in ((-1, 'L'), (1, 'R')): f = part('foot' + k, P['root'], (e * gap, -.04, 0)); f['x'] = e * gap; ball(col, f, (0, 0, .07 * s), (.13 * s, .16 * s, .08 * s))
def face(p, y, z, s=1., x=0., gap=.17, sleepy=False):
    """Cross face with a frown for walking and an open mouth for attacking."""
    for e in (-1, 1):
        q = x + e * gap * s; ball('#35201f', p, (q, y, z), (.052 * s, .03, .068 * s), line=0); ball('#ffffff', p, (q - .016 * s, y - .026, z + .024 * s), (.016 * s, .01, .019 * s), line=0)
        if sleepy: ball(sleepy, p, (q, y - .012, z + .05 * s), (.075 * s, .034, .05 * s), line=0)
        tube('#35201f', p, [(q + e * .09 * s, y - .018, z + .155 * s), (q, y - .018, z + .125 * s), (q - e * .075 * s, y - .018, z + .075 * s)], .021 * s, line=0)
        ball('#ff8fa3', p, (q + e * .11 * s, y + .006, z - .1 * s), (.07 * s, .02, .045 * s), line=0)
    a = part('frown', p); tube('#35201f', a, [(x - .06 * s, y - .012, z - .16 * s), (x, y - .014, z - .115 * s), (x + .06 * s, y - .012, z - .16 * s)], .018 * s, line=0)
    b = part('shout', p); ball('#5b1f2c', b, (x, y - .004, z - .17 * s), (.075 * s, .025, .085 * s), line=0); ball('#ff8492', b, (x, y - .02, z - .205 * s), (.048 * s, .014, .038 * s), line=0)
def disc(name, par, loc, rot=(0, 0, 0)):
    """A frame whose z axis points at the camera, for round things seen from the front."""
    o = empty(name, par, loc); o.rotation_euler = (math.pi / 2 + rot[0], rot[1], rot[2]); return o
def arm(name, par, at, pts, r, col, hand=None, hr=.12):
    a = part(name, par, at); tube(col, a, [(0, 0, 0)] + pts, r); hand and ball(hand, a, pts[-1], hr); return a

# ---------- small enemies ----------
def sock(p):
    feet(p, .2, '#d9715a'); tube('#fff3dc', p, [(-.08, .02, 1.12), (-.08, .02, .8), (-.05, 0, .42), (.2, -.04, .27), (.46, -.06, .29)], .27, seg=24, taper=lambda q: 1 - .12 * max(0, q - .7) * 3)
    ball('#ff8b6b', p, (.5, -.065, .29), (.2, .235, .235), line=.03); ball('#ff8b6b', p, (-.18, .05, .27), (.19, .23, .2), line=.03)
    lathe('#ff8b6b', p, [(.22, 1.2), (.3, 1.18), (.315, 1.08), (.3, .97), (.27, .95)], loc=(-.08, .02, 0), sy=.95)
    for i in range(12): a = i / 12 * TAU; tube('#e8694f', p, [(-.08 + math.cos(a) * .315, .02 + math.sin(a) * .3, 1.15), (-.08 + math.cos(a) * .318, .02 + math.sin(a) * .303, 1.0)], .012, line=0)
    lathe('#7cc4c0', p, [(.284, .9), (.284, .85)], loc=(-.08, .02, 0), sy=.98, line=0); face(p, -.27, .68, .98, x=-.07)
def dust(p):
    for e, k in ((-1, 'L'), (1, 'R')):
        o = part('ear' + k, p, (e * .13, .02, .78)); ball('#a28fce', o, (e * .04, 0, .22), (.09, .07, .26), rot=(0, e * .2, 0)); ball('#f0b6d3', o, (e * .04, -.055, .2), (.045, .03, .18), rot=(0, e * .2, 0), line=0)
    for i in range(15): a = i * 2.4; z = -.8 + 1.5 * i / 14; r = math.sqrt(max(0, 1 - z * z)); ball(['#a28fce', '#b19fd9', '#c0b0e4'][i % 3], p, (math.cos(a) * r * .33, math.sin(a) * r * .26, .5 + z * .3), .19)
    ball('#c9bbec', p, (0, -.1, .5), (.4, .33, .36)); face(p, -.43, .5, 1.0)
    for x in (-.17, .17): ball('#e2d9f8', p, (x, -.3, .17), (.12, .12, .08))
def clock(p):
    feet(p, .24, '#a02a44', 1.1)
    for e, k in ((-1, 'L'), (1, 'R')): tube('#a02a44', p, [(e * .22, 0, .4), (e * .26, 0, .12)], .055); o = part('bell' + k, p, (e * .27, 0, 1.12), (0, e * .5, 0)); lathe('#ffd042', o, [(0, .2), (.14, .17), (.21, .05), (.22, 0), (0, 0)], sy=1); ball('#a02a44', o, (0, 0, .22), .045)
    tube('#a02a44', p, [(-.17, 0, 1.16), (-.15, 0, 1.4), (.15, 0, 1.4), (.17, 0, 1.16)], .035)
    d = disc('d', p, (0, 0, .7)); lathe('#f0566b', d, [(0, -.24), (.4, -.24), (.5, -.16), (.52, 0), (.5, .16), (.43, .22), (.41, .15), (0, .15)], sy=1, seg=56); lathe('#fff7e6', d, [(0, .17), (.41, .17)], sy=1, line=0)
    for i in range(12): a = i / 12 * TAU; ball('#c98d6a', p, (math.sin(a) * .345, -.18, .7 + math.cos(a) * .345), (.022, .015, .022), line=0)
    face(p, -.19, .7, 1.05)
def mail(p):
    feet(p, .28, '#d99a4a'); box('#ffefc9', p, (0, 0, .58), (1.12, .26, .76), r=.07); tube('#e2bd7c', p, [(-.5, -.135, .24), (-.14, -.14, .52)], .018, line=0); tube('#e2bd7c', p, [(.5, -.135, .24), (.14, -.14, .52)], .018, line=0)
    plate('#ffd98e', p, [(-.52, .2), (.52, .2), (.06, -.13), (-.06, -.13)], .05, (0, -.135, .75), (-.04, 0, 0), line=.022); plate('#f0566b', p, HEART(.085), .04, (0, -.185, .7), line=.012); face(p, -.15, .42, .92, gap=.2)
    ball('#f0364f', p, (.54, -.1, .98), (.17, .12, .17)); box('#ffffff', p, (.54, -.225, 1.02), (.042, .03, .13), r=.015, line=0); ball('#ffffff', p, (.54, -.225, .91), .024, line=0)
def dish(p):
    feet(p, .2, '#8fa3c4', 1.1); d = disc('d', p, (0, 0, .82)); lathe('#eef4ff', d, [(0, -.1), (.4, -.1), (.68, .06), (.7, .1), (.66, .11), (.46, .02), (0, .02)], sy=1, seg=60); lathe('#8cc0f5', d, [(.5, .055), (.56, .083)], sy=1, seg=60, line=0)
    a = arm('armL', p, (-.62, .02, .72), [(-.12, 0, -.05), (-.2, 0, .12)], .045, '#b9c6d8'); box('#b9c6d8', a, (-.2, 0, .24), (.2, .06, .1), r=.03, line=.024)
    for x in (-.07, 0, .07): box('#b9c6d8', a, (-.2 + x, 0, .38), (.035, .05, .24), r=.012, line=.02)
    b = arm('armR', p, (.62, .02, .72), [(.12, 0, -.05), (.2, 0, .12)], .045, '#b9c6d8'); ball('#b9c6d8', b, (.2, 0, .34), (.1, .05, .16))
    ball('#e88a3c', p, (-.34, -.14, 1.16), (.15, .05, .09), rot=(0, .5, 0), line=.018); ball('#8bc34f', p, (.38, -.13, .5), (.13, .05, .08), rot=(0, .5, 0), line=.018); ball('#d9574a', p, (-.4, -.12, .47), (.08, .04, .07), line=.016); face(p, -.07, .82, 1.4)
def trash(p):
    feet(p, .24, '#5f7388', 1.1); lathe('#9fb4c9', p, [(0, .06), (.38, .08), (.52, .26), (.54, .5), (.42, .84), (.2, 1.03), (.15, 1.08)], sy=.85, seg=52)
    lathe('#f0566b', p, [(.13, 1.12), (.18, 1.1), (.18, 1.04), (.13, 1.02)], sy=.95); t = part('top', p, (0, 0, 1.1)); lathe('#8299b0', t, [(.13, 0), (.2, .1), (.3, .2)], sy=.9, wave=-.1, n=9)
    for i in range(5): a = -1.2 + i * .6; tube('#c9d8e6', p, [(math.sin(a) * .5, -math.cos(a) * .43, .32), (math.sin(a) * .42, -math.cos(a) * .36, .8)], .012, line=0) if abs(a) > .7 else None
    tube('#ffd042', p, [(.15, -.1, 1.08), (.36, -.2, 1.06), (.5, -.24, .85)], .065); face(p, -.455, .52, 1.2)
def iron(p):
    feet(p, .28, '#7a86a8'); plate('#ff9a6b', p, [(-.58, 0), (.6, 0), (.56, .3), (.3, .52), (-.02, .58), (-.36, .44), (-.55, .2)], .62, (0, 0, .28)); box('#dfe6f2', p, (.01, 0, .24), (1.3, .72, .12), r=.05)
    tube('#3f7fd1', p, [(-.24, 0, .8), (-.22, 0, 1.08), (.02, 0, 1.17), (.3, 0, 1.1), (.4, 0, .74)], .085); ball('#ffd042', p, (.42, -.31, .5), (.06, .04, .06), line=.014); face(p, -.32, .56, 1.0, x=-.05)
    s = part('steam', p, (.62, 0, .3))
    for i, (x, z, r) in enumerate(((.0, .05, .1), (.12, .16, .12), (.02, .3, .09))): ball('#f0f4fb', s, (x, 0, z), r, line=.022)
def phone(p):
    feet(p, .2, '#5a49b8'); box('#7a6ae0', p, (0, 0, .72), (.82, .32, 1.12), r=.13); box('#dff3ff', p, (0, -.155, .88), (.62, .03, .6), r=.03, line=.02); face(p, -.175, .92, 1.0, gap=.14)
    for i in range(6): box('#c9c0ff', p, (-.2 + (i % 3) * .2, -.165, .42 - (i // 3) * .13), (.13, .03, .075), r=.02, line=.01)
    tube('#5a49b8', p, [(.27, .03, 1.25), (.33, .03, 1.52)], .035); ball('#ffd042', p, (.34, .03, 1.56), .065)
    for e, k in ((-1, 'L'), (1, 'R')): o = part('ring' + k, p, (e * .56, 0, .95)); tube('#ffd042', o, [(0, 0, -.18), (e * .09, 0, 0), (0, 0, .18)], .035, line=.02)
def vac(p):
    for x in (-.3, .3): d = disc('w', p, (x, -.2, .14)); lathe('#3b3048', d, [(0, -.06), (.14, -.06), (.15, 0), (.14, .06), (0, .06)], sy=1); lathe('#cfd6ea', d, [(0, .065), (.06, .065)], sy=1, line=0)
    ball('#58b5a8', p, (0, 0, .55), (.56, .48, .45)); lathe('#8be0d2', p, [(0, 1.025), (.27, .97), (.45, .86), (.55, .71), (.57, .64)], sy=.87); box('#3b4a66', p, (-.04, 0, 1.06), (.46, .16, .12), r=.05); face(p, -.485, .52, 1.12)
    h = part('hose', p, (.46, .05, .72)); tube('#5a6b8a', h, [(0, 0, 0), (.24, 0, .25), (.4, -.05, .05), (.36, -.14, -.42)], .075); box('#3b4a66', h, (.36, -.2, -.52), (.36, .3, .12), r=.04)

# ---------- bosses ----------
def car(p, loc, s, col, dk, wheels=True):
    o = empty('car', p, loc); o.scale = (1, 1, 1); box(col, o, (0, 0, .3 * s), (1.6 * s, .8 * s, .42 * s), r=.13 * s); box(col, o, (-.05 * s, 0, .66 * s), (.95 * s, .7 * s, .42 * s), r=.15 * s)
    for e in (-1, 1): box('#d8f1ff', o, (-.05 * s + e * .22 * s, -.345 * s, .67 * s), (.34 * s, .03, .24 * s), r=.04 * s, line=.018)
    box(dk, o, (0, -.4 * s, .17 * s), (1.5 * s, .04, .07 * s), r=.02, line=0); ball('#fff3a8', o, (.72 * s, -.36 * s, .36 * s), (.09 * s, .07 * s, .1 * s), line=.018)
    if wheels:
        for e in (-1, 1): d = disc('w', o, (e * .46 * s, -.36 * s, .1 * s)); lathe('#3b3048', d, [(0, -.08), (.19 * s, -.08), (.2 * s, 0), (.19 * s, .08), (0, .08)], sy=1); lathe('#cfd6ea', d, [(0, .085), (.09 * s, .085)], sy=1, line=0)
    return o
def heap(p):
    cs = ['#6f9be0', '#ffd042', '#f7f0e0', '#7cc4a8', '#f58ab0', '#8f7fd6', '#ff8b6b', '#8bd6c0']
    for i in range(9): a = i / 9 * TAU + .2; ball(cs[i % 8], p, (math.cos(a) * 1.0, math.sin(a) * .6, .3), (.52, .46, .32))
    for i in range(7): a = i / 7 * TAU + .5; ball(cs[(i + 3) % 8], p, (math.cos(a) * .7, math.sin(a) * .42 + .05, .78), (.5, .44, .34))
    ball('#f7f0e0', p, (0, -.5, 1.02), (.84, .5, .6)); t = part('top', p, (0, 0, 1.3))
    for x, y, z, r, c in ((-.38, .1, .05, .42, '#f58ab0'), (.4, .1, .05, .42, '#6f9be0'), (0, .05, .3, .44, '#ff8b6b')): ball(c, t, (x, y, z), (r, r * .85, r * .75))
    tube('#fff3dc', t, [(-.1, -.1, .55), (-.12, -.12, .8), (.08, -.16, .92), (.3, -.18, .84)], .14); lathe('#7cc4c0', t, [(.15, .0), (.17, .1), (.15, .17)], loc=(-.1, -.1, .5), sy=1, line=.024)
    for x in (-.95, .9): tube('#ffffff', p, [(x - .3, -.62, .38), (x, -.72, .42), (x + .3, -.6, .36)], .03, line=0)
    face(p, -1.0, 1.1, 2.2)
    for e, k in ((-1, 'L'), (1, 'R')): a = arm('arm' + k, p, (e * .98, -.1, .95), [(e * .32, -.1, .1), (e * .5, -.15, .42)], .17, '#f7f0e0', '#ff8b6b', .24)
def jam(p):
    c = part('low', p); car(c, (0, 0, 0), 1.75, '#f0566b', '#c23a52'); face(c, -.72, .62, 1.9); box('#fff', c, (0, -.74, .17), (.62, .04, .16), r=.03, line=.02)
    m = part('midcar', p, (0, 0, 1.45)); car(m, (0, 0, 0), 1.2, '#ffd042', '#e0a021'); t = part('topcar', p, (.05, 0, 2.38)); car(t, (0, 0, 0), .85, '#6fb3ee', '#4c8bc7')
    for e, k in ((-1, 'L'), (1, 'R')):
        a = arm('arm' + k, p, (e * 1.2, 0, 1.0), [(e * .22, 0, .1), (e * .34, 0, .45)], .09, '#6b7390'); box('#4a5170', a, (e * .36, 0, .92), (.42, .32, .98), r=.09)
        for i, q in enumerate(('#f0465f', '#ffd042', '#6fcf6a')): ball(q, a, (e * .36, -.165, 1.22 - i * .3), (.115, .05, .115), line=.02)
def tower(p):
    feet(p, .42, '#8fa3c4', 1.7)
    for i in range(5):
        o = part(f'dish{i}', p, (0, 0, .22 + i * .2)); r = 1.05 - i * .07; lathe('#ffd9e4' if i % 2 else '#eef4ff', o, [(0, -.04), (r * .55, -.04), (r, .09), (r * 1.01, .13), (r * .9, .13), (0, .06)], sy=.85, seg=56)
    h = part('head', p, (0, 0, 1.28)); d = disc('d', h, (0, 0, .72)); lathe('#eef4ff', d, [(0, -.12), (.5, -.12), (.84, .06), (.87, .11), (.82, .13), (.58, .03), (0, .03)], sy=1, seg=64); lathe('#8cc0f5', d, [(.62, .062), (.7, .092)], sy=1, seg=64, line=0); face(h, -.09, .74, 1.8)
    ball('#e88a3c', h, (.42, -.16, 1.18), (.19, .06, .1), rot=(0, .6, 0), line=.02); ball('#8bc34f', h, (-.5, -.14, .36), (.13, .05, .09), rot=(0, -.5, 0), line=.02)
    c = part('cup', h, (0, 0, 1.56)); lathe('#ff8b6b', c, [(0, 0), (.24, 0), (.3, .38), (.25, .38), (.24, .3), (0, .3)], sy=1); lathe('#5a3018', c, [(0, .31), (.25, .31)], sy=1, line=0); tube('#ff8b6b', c, [(.27, 0, .31), (.46, 0, .28), (.42, 0, .1), (.26, 0, .1)], .045)
    for e, k in ((-1, 'L'), (1, 'R')): a = arm('arm' + k, p, (e * .82, 0, .95), [(e * .3, -.05, .02), (e * .46, -.1, .3)], .085, '#b9c6d8'); d = disc('d', a, (e * .5, -.12, .5)); lathe('#eef4ff', d, [(0, -.05), (.18, -.05), (.33, .03), (.3, .05), (0, 0)], sy=1); lathe('#8cc0f5', d, [(.2, .022), (.24, .035)], sy=1, line=0)
def snooze(p):
    feet(p, .5, '#5a3192', 2.1)
    for e, k in ((-1, 'L'), (1, 'R')): tube('#5a3192', p, [(e * .45, 0, .6), (e * .52, 0, .2)], .12); o = part('bell' + k, p, (e * .74, .05, 2.02), (0, e * .62, 0)); lathe('#ffd042', o, [(0, .36), (.24, .31), (.38, .1), (.4, 0), (0, 0)], sy=1); ball('#d99a1f', o, (0, 0, .4), .08)
    d = disc('d', p, (0, 0, 1.25)); lathe('#9a6ae0', d, [(0, -.45), (.75, -.45), (.95, -.3), (1.0, 0), (.96, .28), (.84, .36), (.8, .26), (0, .26)], sy=1, seg=64); lathe('#fff7e6', d, [(0, .28), (.8, .28)], sy=1, seg=64, line=0)
    for i in range(12): a = i / 12 * TAU; ball('#b48ad8', p, (math.sin(a) * .68, -.3, 1.25 + math.cos(a) * .68), (.045, .02, .045), line=0)
    face(p, -.31, 1.22, 2.0, sleepy='#c9b3ee'); c = part('cap', p, (0, .02, 2.02))
    tube('#4f86d8', c, [(0, 0, 0), (.02, 0, .2), (.2, -.02, .5), (.55, -.06, .66), (.9, -.12, .5), (1.05, -.16, .15)], .72, seg=32, taper=lambda q: max(.08, (1 - q) ** 1.6 + .08)); lathe('#fff3dc', c, [(.62, .1), (.78, .08), (.84, -.02), (.78, -.12), (.62, -.12)], sy=.8); q = part('pom', c, (1.08, -.17, .04)); ball('#fff3dc', q, (0, 0, 0), .17)
    for x, z in ((-.3, .22), (.1, .34)): plate('#ffe88a', c, H.STAR(.1), .03, (x, -.52 + z * .35, z), (-.5, 0, 0), line=0)
def deadline(p):
    feet(p, .5, '#3b3048', 1.9)
    for e in (-1, 1): tube('#4a3a6a', p, [(e * .4, 0, .3), (e * .46, 0, .14)], .1)
    for z in (.42, 2.52): lathe('#8a5ac4', p, [(0, -.14), (.86, -.14), (.92, -.08), (.92, .08), (.86, .14), (0, .14)], loc=(0, 0, z), sy=.75, seg=56); lathe('#b58ae6', p, [(.924, .0), (.924, .07)], loc=(0, 0, z), sy=.75, seg=56, line=0)
    lathe('#dff3ff', p, [(.6, .54), (.72, .75), (.68, 1.05), (.36, 1.32), (.17, 1.45), (.36, 1.58), (.72, 1.86), (.76, 2.15), (.64, 2.4)], sy=.8, seg=60)
    lathe('#ffc65c', p, [(.62, .56), (.735, .75), (.72, .86), (0, .87)], sy=.81, seg=60, line=0); lathe('#ffc65c', p, [(.3, 1.52), (.55, 1.7)], sy=.82, seg=60, line=0); lathe('#ffc65c', p, [(.45, 1.62), (.735, 1.86), (.75, 1.95)], sy=.82, seg=60, line=0)
    face(p, -.64, 2.08, 1.75, gap=.18); c = part('cap', p, (0, 0, 2.66)); lathe('#f0465f', c, [(0, .3), (.2, .28), (.24, .2), (.24, 0), (0, 0)], sy=1); ball('#ffffff', c, (0, 0, .33), .07)
    for e, k in ((-1, 'L'), (1, 'R')): arm('arm' + k, p, (e * .72, 0, 1.75), [(e * .3, -.05, -.08), (e * .5, -.12, -.35 if e > 0 else .3)], .09, '#4a3a6a', '#fff3dc', .17)
def hoover(p):
    for x in (-.55, .55): d = disc('w', p, (x, -.45, .24)); lathe('#3b3048', d, [(0, -.1), (.24, -.1), (.26, 0), (.24, .1), (0, .1)], sy=1); lathe('#cfd6ea', d, [(0, .105), (.11, .105)], sy=1, line=0)
    ball('#e0566f', p, (0, 0, 1.05), (1.0, .82, .86)); lathe('#ff8fa0', p, [(0, 1.96), (.44, 1.87), (.77, 1.66), (.96, 1.38), (1.02, 1.2)], sy=.83, seg=56); ball('#fff3dc', p, (0, -.33, .98), (.8, .6, .62), line=.02); face(p, -.935, 1.0, 1.9)
    c = part('cap', p, (0, 0, 1.86)); plate('#ffd042', c, [(-.5, 0), (-.58, .52), (-.27, .24), (0, .6), (.27, .24), (.58, .52), (.5, 0)], .34, (0, 0, 0))
    for x, q in ((-.27, '#4cc3e8'), (0, '#f0465f'), (.27, '#4cc3e8')): ball(q, c, (x, -.18, .12), (.075, .04, .075), line=.016)
    h = part('hose', p, (.82, .05, 1.35)); tube('#4a5170', h, [(0, 0, 0), (.38, .02, .42), (.82, -.05, .3), (.88, -.18, -.4), (.8, -.28, -.95)], .15)
    box('#39406b', h, (.78, -.34, -1.12), (.78, .52, .22), r=.07); box('#ffd042', h, (.78, -.6, -1.12), (.6, .03, .06), r=.01, line=0)
def monday(p):
    for e, k in ((-1, 'L'), (1, 'R')): f = part('foot' + k, P['root'], (e * .55, -.04, 0)); f['x'] = e * .55; ball('#2b2340', f, (0, -.05, .12), (.3, .34, .14)); tube('#39406b', f, [(0, .04, .15), (-e * .05, .04, .62)], .16)
    box('#eef1fb', p, (0, 0, 1.75), (2.5, .5, 2.4), r=.16); box('#f0465f', p, (0, -.02, 2.62), (2.52, .52, .68), r=.15); box('#c72c4c', p, (0, -.265, 2.3), (2.4, .02, .07), r=.01, line=0)
    f = bpy.data.curves.new('sen', 'FONT'); f.body = 'SEN'; f.size = .66; f.align_x, f.align_y = 'CENTER', 'CENTER'; f.extrude = .02; f.offset = .028; f.space_character = 1.08; f.materials.append(H.toon('#ffffff')); o = bpy.data.objects.new('sen', f); bpy.context.collection.objects.link(o); o.parent = p; o.location = (0, -.3, 2.61); o.rotation_euler = (math.pi / 2, 0, 0)
    for e in (-1, 1): box('#cfd6ea', p, (e * .72, -.05, 3.0), (.15, .34, .46), r=.06)
    for r in range(4):
        for c in range(5): box('#ffd9a0' if (r, c) == (3, 4) else '#d6dcf0', p, (-.88 + c * .44, -.255, 2.05 - r * .36), (.36, .02, .28), r=.03, line=0)
    face(p, -.29, 1.68, 2.9); plate('#4f86d8', p, [(-.13, .3), (.13, .3), (.08, .17), (.2, -.32), (0, -.48), (-.2, -.32), (-.08, .17)], .06, (0, -.32, .82))
    for z in (.72, .56): box('#ffe88a', p, (0, -.36, z), (.2, .015, .05), r=.005, rot=(0, .15, 0), line=0)
    a = arm('armL', p, (-1.25, 0, 1.9), [(-.28, -.1, -.22), (-.36, -.2, -.62)], .15, '#cfd6ea', '#ffffff', .22); box('#8a5a3c', a, (-.38, -.24, -1.0), (.72, .26, .5), r=.06); box('#ffd042', a, (-.38, -.38, -.92), (.14, .03, .1), r=.02, line=.014)
    b = arm('armR', p, (1.25, 0, 1.9), [(.28, -.1, -.18), (.42, -.22, -.42)], .15, '#cfd6ea', '#ffffff', .22); lathe('#ff8b6b', b, [(0, 0), (.2, 0), (.24, .38), (.19, .38), (.18, .3), (0, .3)], loc=(.44, -.42, -.52), sy=1); lathe('#5a3018', b, [(0, .32), (.19, .32)], loc=(.44, -.42, -.52), sy=1, line=0)

# ---------- animation ----------
S = lambda v: 0 if v <= 0 else 1 if v >= 1 else v * v * (3 - 2 * v)
def pose(name, boss, ph, at=None):
    """ph runs through a walking loop; at runs 0..1 through wind-up, strike and recovery."""
    s, c = math.sin(ph * TAU), math.cos(ph * TAU); wind = hit = 0.
    if at is not None: wind = S(at / .5) * (1 - S((at - .55) / .15)); hit = S((at - .55) / .15) * (1 - S((at - .76) / .24)); s = c = 0.
    b = P['body']; hop = .1 if not boss else .06; up = abs(s) ** .8 * hop
    k = 1 - .13 * wind + .13 * hit + (.035 * math.cos(ph * TAU * 2 + 2.4) if at is None else 0); b.location.z = up + .1 * hit; b.scale = (1 / k ** .5, 1 / k ** .5, k); b.rotation_euler = (-.16 * wind + .26 * hit, s * (.09 if not boss else .055), 0)
    for q, e in (('L', 1), ('R', -1)):
        f = P.get('foot' + q)
        if f: f.location = (f['x'], -.04 - .13 * e * c * (at is None), .13 * max(0, e * s) + .05 * hit)
        a = P.get('arm' + q); g = -e                       # left arm swings against the left foot
        if a: a.rotation_euler = (-.35 * e * s - .5 * hit, -g * (.12 * c + 1.0 * wind - .55 * hit), 0)
        r = P.get('ear' + q) or P.get('bell' + q)
        if r: r.rotation_euler = (.12 * math.sin(ph * TAU * 2 - .8), (.62 if name == 'snooze' else .5 if name == 'clock' else 0) * g + (.16 * math.sin((at or 0) * TAU * 3) if at is not None else .06 * c), 0)
        r = P.get('ring' + q)
        if r: z = 1 + .3 * wind + .5 * hit + .12 * abs(c); r.scale = (z, z, z)
    for q, l in (('top', .1), ('cap', .07), ('cup', .12), ('hose', .05), ('pom', .3)):
        if q in P: P[q].rotation_euler = (-.1 * hit, -l * math.sin(ph * TAU - .9) * (at is None) - (.24 * wind if q == 'hose' else 0) + (.12 * hit if q != 'hose' else 0), 0)
    if name == 'tower':
        for i in range(5): P[f'dish{i}'].location.x = (.06 * math.sin(ph * TAU - i * .5) if at is None else .05 * math.sin(at * 30 + i * 2) * wind) * (1 + i * .25)
        P['head'].location.x = .11 * math.sin(ph * TAU - 2.6) if at is None else 0; P['head'].rotation_euler = (0, .05 * math.sin(ph * TAU - 2.6) * (at is None), 0)
    if name == 'jam':
        for i, q in enumerate(('midcar', 'topcar')): P[q].location.x = (.05 * (i + 1)) * math.sin(ph * TAU - .8 - i * .6) * (at is None); P[q].location.z = (1.45, 2.38)[i] + .05 * abs(math.sin(ph * TAU - .5)) + (.22 + .16 * i) * hit; P[q].rotation_euler = (0, .05 * math.sin(ph * TAU - i) + .1 * hit * (1 if i else -1), 0)
    if name == 'hoover' and at is not None: z = 1 + .16 * wind; b.scale = (z, z, z)
    if name == 'deadline' and at is not None: b.rotation_euler = (0, .09 * math.sin(at * TAU * 4), 0); z = 1 + .13 * wind + .1 * hit; b.scale = (z, z, z)
    if 'steam' in P: z = .8 + .35 * abs(c) + .6 * hit; P['steam'].scale = (z, z, z)
    for q, on in (('frown', at is None or at < .3), ('shout', at is not None and at >= .3)): H.show(P[q], on)

# name: (maker, width, height, ground to bottom edge, elevation, yaw)
E = {'sock': (sock, 1.75, 1.9, .24, 9, 12), 'dust': (dust, 1.6, 2.0, .24, 9, 12), 'clock': (clock, 1.8, 2.15, .24, 9, 14), 'mail': (mail, 1.7, 1.65, .24, 9, 14), 'plate': (dish, 2.5, 2.1, .24, 9, 12), 'trash': (trash, 1.8, 2.05, .28, 10, 12), 'iron': (iron, 2.1, 1.85, .28, 10, 14), 'phone': (phone, 1.85, 2.35, .24, 9, 14), 'vac': (vac, 2.9, 1.8, .28, 10, 10),
     'laporan': (X.laporan, 1.6, 2.2, .24, 9, 14), 'revisi': (X.revisi, 1.95, 1.95, .24, 9, 12), 'printer': (X.printer, 2.0, 2.4, .34, 12, 14), 'keranjang': (X.keranjang, 1.9, 1.95, .28, 12, 10), 'laptop': (X.laptop, 1.9, 2.3, .36, 11, 12), 'chat': (X.chat, 1.7, 1.65, .24, 6, 12)}
BOSS = {'heap': (heap, 4.1, 3.4, .5, 12, 10), 'jam': (jam, 4.3, 4.6, .5, 10, 10), 'tower': (tower, 3.7, 4.3, .5, 11, 10), 'snooze': (snooze, 3.5, 4.0, .45, 9, 10), 'deadline': (deadline, 4.0, 4.2, .4, 9, 10), 'hoover': (hoover, 5.4, 3.7, .45, 10, 8), 'monday': (monday, 5.4, 4.4, .5, 7, 0)}
X.feet = feet; X.grump = lambda p, y, z, s=1., x=0., gap=.17: face(p, y, z, s, x, gap)

if __name__ == '__main__':
    for name in WANT or [*E, *BOSS]:
        boss = name in BOSS; make, w, h, g, el, yaw = (BOSS if boss else E)[name]; sc = H.stage(); P.clear(); root = part('root', None); make(part('body', root)); root.rotation_euler = (0, 0, math.radians(yaw)); e = math.radians(el); ppu = 88 if boss else 110
        sc.render.resolution_x, sc.render.resolution_y = round(w * ppu), round(h * ppu); cam = sc.camera; cam.data.ortho_scale = max(w, h)
        t = Vector((0, math.sin(e), math.cos(e))) * (h / 2 - g); cam.location = t + Vector((0, -math.cos(e), math.sin(e))) * 14; cam.rotation_euler = (math.pi / 2 - e, 0, 0)
        n = BOSSHIT if boss else HIT; fr = [(i / WALK, None) for i in range(WALK)] + [(0, (i + .5) / n) for i in range(n)]
        if MODE == 'test': fr = [fr[0], fr[3], fr[9], fr[WALK + n // 2 - 1], fr[WALK + int(n * .72)]]
        d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
        for i, f in enumerate(fr): pose(name, boss, *f); sc.render.filepath = os.path.join(d, f'{i:02d}.png'); bpy.ops.render.render(write_still=True)
        print('DONE', name, flush=True)
