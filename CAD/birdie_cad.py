"""Birdie - parametric CAD model (CadQuery 2.x).      python birdie_cad.py [output folder]

x = distance back from the front of the fuselage, y = to the right, z = up from the bottom of the fuselage. All in mm.
[D] = written on or scaled from the design side view, [J] = from the journal / photos, [A] = assumed, change it if you know better.
"""
import math, os, sys
import cadquery as cq
HERE = os.path.dirname(os.path.abspath(__file__))
T = 5.0                                    # [J] Depron thickness
# ---- fuselage
L, NOSE, TAPER = 1000.0, 100.0, 628.0      # [D] length, [J] nose length, [D] where the tail taper starts
W, H = 136 + 2*T, 96 + 2*T                 # [J] 136 x 96 inside
NOSE_W, TAIL_W = 80.0, 50.0                # [A] width at the motor and at the tail end
TAIL_LO, TAIL_HI = 33.0, 72.0              # [D] scaled
# ---- bay
BALL, ROWS, ACROSS = 43.0, 9, 3            # [J] ball size, [D] 9 rows of 3
BAY0, BAY1 = 119.0, 509.0                  # [A] inner faces of the two end frames, 390 for 387 of balls
RAISE = 12.0                               # [A] how much the far edge of the floor is lifted
# ---- side door
DOOR0, DOOR1, DOOR_Z0, DOOR_Z1 = 102.0, 526.0, 5.0, 86.0   # [A]
HINGE = (W/2, DOOR_Z0)                     # y, z of the tape hinge
SERVO, ARM, PIN, ROD = (46.0, 26.0), 16.0, (62.0, 14.0), 24.07   # [A] servo shaft, arm length, horn pin (closed), rod length
ARM_X = (108.0, 520.0)                     # planes in which the two arms swing
OPEN = 100.0                               # degrees
# ---- wing
SPAN, CHORD, WING_X = 990.0, 280.0, 232.0  # [D]
AIL_L, AIL_C = 340.0, 56.0                 # [A]
CG = WING_X + 70                           # [D]
# ---- tail
STAB, STAB_C, STAB_TIP, ELEV = 430.0, 200.0, 110.0, 50.0   # [D] [D] [A] [A]
FIN_H, FIN_ROOT, FIN_TIP = 160.0, (895.0, 1000.0), (940.0, 985.0)   # [D]
STAB_Z = 76.0
# ---- under the plane
RAIL_H, RAIL_X, RAIL_Y, RAIL_T = 83.0, (158.0, 448.0), 50.0, 15.0   # [A] deep enough to keep a 10 inch prop off the ground, [D], [A], [A]
PROP_D, MOTOR_Z = 254.0, 53.0              # [D] 10x7
FOAM, YEL, GRN, BLU, WOOD = (.97,.97,.95), (1,.82,.05), (.1,.72,.25), (.1,.4,.85), (.76,.6,.38)
BLK, STEEL, COP, EPP, BALLC, SRV = (.12,.12,.13), (.7,.7,.72), (.85,.45,.2), (.35,.4,.45), (1,1,1), (.15,.3,.8)

def box(x0, x1, y0, y1, z0, z1): return cq.Workplane("XY").box(x1-x0, y1-y0, z1-z0, centered=False).translate((x0, y0, z0))
def prism_xz(pts, y0, y1): return cq.Workplane("XZ", origin=(0, y1, 0)).polyline(pts).close().extrude(y1-y0)
def prism_xy(pts, z0, z1): return cq.Workplane("XY", origin=(0, 0, z0)).polyline(pts).close().extrude(z1-z0)
def prism_yz(pts, x0, x1): return cq.Workplane("YZ", origin=(x0, 0, 0)).polyline(pts).close().extrude(x1-x0)
def rod(a, b, d):
    a, b = cq.Vector(*a), cq.Vector(*b); v = b-a
    return cq.Workplane(obj=cq.Solid.makeCylinder(d/2, v.Length, a, v.normalized()))

def loft(secs):
    """one block per pair of rectangles (x, half width, z low, z high)"""
    r = None
    for (x0, w0, a0, b0), (x1, w1, a1, b1) in zip(secs, secs[1:]):
        wires = [cq.Wire.makePolygon([cq.Vector(x, -w, a), cq.Vector(x, w, a), cq.Vector(x, w, b), cq.Vector(x, -w, b)], close=True) for x, w, a, b in ((x0, w0, a0, b0), (x1, w1, a1, b1))]
        s = cq.Workplane(obj=cq.Solid.makeLoft(wires, True)); r = s if r is None else r.union(s)
    return r

def airfoil():
    p = [tuple(map(float, l.split())) for l in open(os.path.join(HERE, "s1223.dat")).read().splitlines()[1:] if l.strip()]
    i = min(range(len(p)), key=lambda k: p[k][0]); up, lo = p[:i+1], p[i:]
    thin = lambda c: [c[0]] + c[6:-3:6] + [c[-1]]
    return thin(up), thin(lo)

def turn(p, deg):
    """a (y, z) point fixed to the door, after the door has opened by deg"""
    a = math.radians(deg); y, z = p[0]-HINGE[0], p[1]-HINGE[1]
    return HINGE[0]+y*math.cos(a)+z*math.sin(a), HINGE[1]-y*math.sin(a)+z*math.cos(a)

def arm_tip(deg):
    """where the end of the servo arm has to be for this door angle (four-bar linkage), and its angle"""
    P = turn(PIN, deg); d = math.dist(SERVO, P); c = (ARM**2+d*d-ROD**2)/(2*ARM*d)
    if abs(c) > 1: raise ValueError("linkage can't reach %s degrees" % deg)
    ph = math.atan2(P[1]-SERVO[1], P[0]-SERVO[0]) - math.acos(c)
    return (SERVO[0]+ARM*math.cos(ph), SERVO[1]+ARM*math.sin(ph)), math.degrees(ph), P

def build(door=0.0):
    g = {k: [] for k in ("Fuselage", "Payload_bay", "Side_door", "Wing", "Tail", "Electronics", "Undercarriage")}
    add = lambda grp, name, wp, col: g[grp].append((name, wp, col))
    # fuselage, folded from one sheet, so it is one body
    shell = loft([(0, NOSE_W/2, 0, H), (NOSE, W/2, 0, H), (TAPER, W/2, 0, H), (L, TAIL_W/2, TAIL_LO, TAIL_HI)]).cut(
        loft([(0, NOSE_W/2-T, T, H-T), (NOSE, W/2-T, T, H-T), (TAPER, W/2-T, T, H-T), (L, TAIL_W/2-T, TAIL_LO+T, TAIL_HI-T)]))
    hatch = box(10, 92, -28, 28, H-T, H); shell = shell.cut(hatch)
    shell = shell.cut(box(DOOR0, DOOR1, W/2-T, W/2, DOOR_Z0, DOOR_Z1))
    pegs = [rod((x, -95, 96), (x, 95, 96), 5) for x in (222, 532)]
    for p in pegs: shell = shell.cut(p)
    # tail
    root, tipLE, half = L-STAB_C, L-STAB_TIP, STAB/2
    plan = prism_xy([(root, 0), (tipLE, half), (L, half), (L, -half), (tipLE, -half)], STAB_Z, STAB_Z+T); hx = L-ELEV
    stab, elev = plan.intersect(box(0, hx-1, -half, half, 0, H*2)), plan.intersect(box(hx+1, L, -half, half, 0, H*2))
    zf = STAB_Z+T; fin = prism_xz([(FIN_ROOT[0], zf), (FIN_TIP[0], zf+FIN_H), (FIN_TIP[1], zf+FIN_H), (FIN_ROOT[1], zf)], -T/2, T/2)
    rx = 955; rudder = fin.intersect(box(rx+1, L, -T, T, zf+3, 400)); fin = fin.intersect(box(0, rx-1, -T, T, 0, 400))
    for a in (902, 930): fin = fin.union(box(a, a+16, -T/2, T/2, STAB_Z, zf))
    stab = stab.cut(fin); shell = shell.cut(plan).cut(fin)
    add("Fuselage", "fuselage_shell", shell, FOAM); add("Fuselage", "nose_hatch", hatch, FOAM)
    add("Fuselage", "motor_plate", box(-3, 0, -NOSE_W/2, NOSE_W/2, MOTOR_Z-40, MOTOR_Z+40), WOOD)
    for n, p in zip(("front", "rear"), pegs): add("Fuselage", "wing_peg_"+n, p, WOOD)
    for n, s, c in (("stabiliser", stab, GRN), ("elevator", elev, GRN), ("fin", fin, GRN), ("rudder", rudder, YEL)): add("Tail", n, s, c)
    # bay
    i = W/2-T
    for n, x in (("front", BAY0-T), ("rear", BAY1)): add("Payload_bay", "bay_frame_"+n, box(x, x+T, -i, i, T, H-T), FOAM)
    a = math.asin(RAISE/(2*i)); ca, sa = math.cos(a), math.sin(a); y0, z0 = i-1.0, 2*T; ln = (2*i-2)/ca
    up = lambda s, n: (y0-s*ca+n*sa, z0+s*sa+n*ca)            # s = up the slope, n = away from the floor
    ramp = prism_yz([up(0, 0), up(ln-1, 0), up(ln-1, -T), up(0, -T)], BAY0, BAY1); add("Payload_bay", "ramp_floor", ramp, FOAM)
    n = 9
    for k in range(n):
        x = BAY0+8+k*(BAY1-BAY0-16-T)/(n-1); s0, s1 = ln-26, ln-4
        add("Payload_bay", "ramp_support_%d" % (k+1), prism_yz([up(s0, -T), up(s1, -T), (up(s1, -T)[0], T), (up(s0, -T)[0], T)], x, x+T), FOAM)
    r = BALL/2; s0 = r*(1+sa)/ca          # the first ball touches the door side
    for c in range(ROWS):
        for k in range(ACROSS):
            yy, zz = up(s0+k*BALL, r); add("Payload_bay", "golf_ball_%d" % (c*ACROSS+k+1), cq.Workplane("XY").sphere(r-.02).translate((BAY0+1.5+r+c*BALL, yy, zz)), BALLC)
    # side door, two MG90S with control rods
    (ty, tz), ph, P = arm_tip(door)
    panel = box(DOOR0+1, DOOR1-1, W/2-T, W/2, DOOR_Z0+.5, DOOR_Z1-1)
    swing = lambda s: s.rotate((0, HINGE[0], HINGE[1]), (1, HINGE[0], HINGE[1]), -door)
    add("Side_door", "side_door", swing(panel), BLU)
    for j, (n, X) in enumerate(zip(("front", "rear"), ARM_X)):
        d = 1 if j == 0 else -1                               # the front servo looks back, the rear one looks forward
        X0 = X-d*1.0; sx = lambda u: X0-d*u
        lo = lambda u, v: (min(sx(u), sx(v)), max(sx(u), sx(v)))
        sy, sz = SERVO
        body = box(*lo(5, 28), sy-6.1, sy+6.1, sz-5.9, sz+16.9).union(box(*lo(10, 12.5), sy-6.1, sy+6.1, sz-10.7, sz+21.7)).union(rod((sx(0.2), sy, sz), (sx(5), sy, sz), 5))
        add("Side_door", "MG90S_door_"+n, body, BLK)
        u = ((ty-sy)/ARM, (tz-sz)/ARM); q = (-u[1]*3, u[0]*3)
        add("Side_door", "servo_arm_"+n, prism_yz([(sy-u[0]*4+q[0], sz-u[1]*4+q[1]), (ty+u[0]*3+q[0]*.7, tz+u[1]*3+q[1]*.7), (ty+u[0]*3-q[0]*.7, tz+u[1]*3-q[1]*.7), (sy-u[0]*4-q[0], sz-u[1]*4-q[1])], *lo(-1.4, 0)), BALLC)
        hz = prism_yz([(W/2-T, 8), (W/2-T, 24), (PIN[0]-2.5, PIN[1]+3), (PIN[0]-2.5, PIN[1]-3)], *lo(-1.4, 0)); add("Side_door", "door_horn_"+n, swing(hz), BALLC)
        add("Side_door", "control_rod_"+n, rod((sx(-2.4), ty, tz), (sx(-2.4), *P), 1.5), STEEL)
    # wing
    up_, lo_ = airfoil(); zmin = min(p[1] for p in lo_); pt = lambda p: (WING_X+p[0]*CHORD, H+(p[1]-zmin)*CHORD)
    sec = cq.Workplane("XZ", origin=(0, SPAN/2, 0)).moveTo(*pt(up_[0])).spline([pt(p) for p in up_[1:]], includeCurrent=True).spline([pt(p) for p in lo_[1:]], includeCurrent=True).close().extrude(SPAN)
    xs = WING_X+.3*CHORD; mid = (min(up_, key=lambda p: abs(p[0]-.3))[1]+min(lo_, key=lambda p: abs(p[0]-.3))[1])/2; zs = pt((0, mid))[1]
    spar = rod((xs, -SPAN/2, zs), (xs, SPAN/2, zs), 6); add("Wing", "carbon_tube", spar.cut(rod((xs, -SPAN/2, zs), (xs, SPAN/2, zs), 4)), BLK)
    wing = sec.cut(spar); xa = WING_X+CHORD-AIL_C
    for n, s in (("left", -1), ("right", 1)):
        ya, yb = sorted((s*(SPAN/2-4-AIL_L), s*(SPAN/2-4)))
        add("Wing", "aileron_"+n, sec.intersect(box(xa+1, 900, ya+1, yb-1, 0, 400)), YEL); wing = wing.cut(box(xa-1, 900, ya, yb, 0, 400))
        ym = s*(SPAN/2-4-AIL_L/2); topz = pt((0, min(up_, key=lambda p: abs(p[0]-.67))[1]))[1]
        sv = box(xa-50, xa-27, ym-12, ym+12, topz-14, topz-2); wing = wing.cut(sv); add("Electronics", "servo_aileron_"+n, sv, SRV)
        ey = s*(SPAN/2+T/2); add("Wing", "endplate_"+n, cq.Workplane("XZ", origin=(WING_X+CHORD/2, ey+T/2, H+30)).rect(CHORD+20, 90).extrude(T).edges("|Y").fillet(18), YEL)
        prof = [pt(p) for p in lo_ if .06 < p[0] < .93]; sd = prism_xz([(prof[0][0], H)]+prof+[(prof[-1][0], H)], s*(W/2-T/2)-T/2, s*(W/2-T/2)+T/2)
        add("Wing", "wing_saddle_"+n, sd.cut(sec), FOAM)
    add("Wing", "wing", wing, YEL)
    # electronics
    can = lambda x0, x1, d: rod((x0, 0, MOTOR_Z), (x1, 0, MOTOR_Z), d)
    add("Electronics", "motor_D3536-5", can(-41, -5, 35).union(can(-5, -3, 25)), COP); add("Electronics", "motor_shaft", can(-62, -41, 5), STEEL)
    blade = cq.Workplane("XY").polyline([(-7, 6), (-12, 45), (-10, 95), (-4, PROP_D/2), (3, PROP_D/2), (8, 95), (9, 45), (7, 6)]).close().extrude(2, both=True)
    hub = can(-56, -46, 14).cut(can(-62, -41, 5)); prop = hub
    for s in (0, 180): prop = prop.union(blade.rotate((0, 0, 0), (0, 1, 0), 68).rotate((0, 0, 0), (1, 0, 0), 90+s).translate((-51, 0, MOTOR_Z)))
    add("Electronics", "propeller_10x7", prop.cut(can(-62, -41, 5)), BLK)
    add("Electronics", "ESC_Skywalker_50A_V2", box(15, 75, -12.5, 12.5, T, T+8), BLK); add("Electronics", "battery_4S_1300mAh", box(10, 85, -17.5, 17.5, 16, 50), BLU)
    add("Electronics", "receiver_FS-iA6B", box(20, 67, -13.1, 13.1, 54, 69), BLK)
    sr = box(908, 931, 8, 20, zf, zf+22); add("Electronics", "servo_rudder", sr, SRV); se = box(890, 913, -58, -46, STAB_Z-22, STAB_Z); add("Electronics", "servo_elevator", se, SRV)
    add("Tail", "rudder_horn", box(960, 966, T/2, 16, zf+16, zf+18), BALLC); add("Tail", "rudder_pushrod", rod((931, 14, zf+19), (963, 14, zf+19), 1.5), STEEL)
    add("Tail", "elevator_horn", box(954, 960, -53, -51, STAB_Z-16, STAB_Z), BALLC); add("Tail", "elevator_pushrod", rod((913, -54, STAB_Z-13), (957, -54, STAB_Z-13), 1.5), STEEL)
    # skids
    x0, x1 = RAIL_X
    for n, s in (("left", -1), ("right", 1)):
        add("Undercarriage", "skid_rail_"+n, prism_xz([(x0+6, 0), (x0, -RAIL_H*.55), (x0+6, -RAIL_H*.8), (x0+18, -RAIL_H*.95), (x0+32, -RAIL_H), (x1, -RAIL_H), (x1, 0)], s*RAIL_Y-RAIL_T/2, s*RAIL_Y+RAIL_T/2), EPP)
    add("Undercarriage", "tail_skid", rod((992, 0, TAIL_LO-.8), (1010, 0, -RAIL_H+11), 2), STEEL)
    return g

def assembly(g, only=None):
    A = cq.Assembly(name="Birdie" if not only else only)
    for grp, parts in g.items():
        if only and grp != only: continue
        S = cq.Assembly(name=grp)
        for n, w, c in parts: S.add(w, name=n, color=cq.Color(*c))
        A.add(S, name=grp) if not only else None
        if only: return S
    return A

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else HERE; os.makedirs(out, exist_ok=True); g = build(0)
    assembly(g).save(os.path.join(out, "Birdie.step"))
    for k in g: assembly(g, k).save(os.path.join(out, "Birdie_%s.step" % k))
    assembly(build(OPEN)).save(os.path.join(out, "Birdie_door_open.step"))
