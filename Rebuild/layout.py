"""Birdie V2 reconstruction. Run with Python, CadQuery 2.7 and ezdxf 1.x.
All dimensions in mm. The build guide identifies reconstruction choices.
x goes aft from the firewall face, y towards the door, z up from the belly.
"""
from pathlib import Path
import math, sys
import cadquery as cq
import ezdxf

out=Path(sys.argv[1] if len(sys.argv)>1 else 'exports')
out.mkdir(parents=True,exist_ok=True)
# Bay layout. Keep the same reference for the wing, frame and band stations.
F,R=155,545
A,B=F-16,R+16
G,H=A-20,B+20
WING=265
CHORD,SPAN=300,1000
assert R-F>=43*9 and 100<G<A<F<R<B<H<600
assert G+5<A and H-5>B
assy=cq.Assembly(name='Birdie_V2_reconstruction')
colors={'shell':'#478DBE','door':'#FF9648','wood':'#C79559','wing':'#FED04E','tail':'#35A87D','foam':'#DFE9EE','arm':'#3A385A','ball':'#FCFCF9'}
def add(name,w,shade):
    shape=w.val() if isinstance(w,cq.Workplane) else w
    assert shape.isValid() and shape.Volume()>0,name
    assy.add(shape,name=name,color=cq.Color(colors[shade]))
def box(a,b,c,d,e,f):
    return cq.Workplane().box(b-a,d-c,f-e,centered=False).translate((a,c,e))
def rod(a,b,d):
    v=cq.Vector(*b)-cq.Vector(*a)
    return cq.Solid.makeCylinder(d/2,v.Length,cq.Vector(*a),v.normalized())
def loft(sections):
    return cq.Solid.makeLoft([cq.Wire.makePolygon([cq.Vector(x,y,z) for y,z in
        [(-w,l),(w,l),(w,h),(-w,h)]],close=True) for x,w,l,h in sections],ruled=True)
outer=loft([(3,40,0,106),(100,73,0,106),(600,73,0,106),(860,25,50,106)])
inner=loft([(3,35,5,101),(100,68,5,101),(600,68,5,101),(860,20,55,101)])
shell=outer.cut(inner).cut(box(A,B,67,74,5,86).val())
for x in (G,H):
    shell=shell.cut(rod((x,-80,96),(x,80,96),5))
add('shell',shell,'shell')
add('firewall',box(0,3,-40,40,0,106),'wood')
for x in (F-5,R):add('frame_'+str(x),box(x,x+5,-68,68,5,101),'foam')
def cross(x,pts,l):
    return cq.Workplane('YZ',origin=(x,0,0)).polyline(pts).close().extrude(l)
add('ramp',cross(F,[(-68,17),(-68,22),(68,10),(68,5)],R-F),'foam')
for k in range(7):
    add('wedge_'+str(k),cross(F+10+k*(R-F-25)/6,[(-68,5),(-68,17),(68,5)],5),'foam')
# Three touching balls along the slope. Centre 9 rows with 1.5 mm spare per end.
angle=math.atan2(12,136)
for i in range(9):
    for j in (-1,0,1):
        y=43*j*math.cos(angle)
        z=16-y*math.tan(angle)+21.5/math.cos(angle)
        add('ball_%02d'%(i*3+j+2),cq.Workplane().sphere(21.5).translate(((R+F)/2+(i-4)*43,y,z)),'ball')
panel=box(A+1,B-1,68,73,6,85).val()
# End views taken from original design. Volumes stand in for the servo cases.
# Only the end stations move. Verify the swept path with the actual hardware.
def linkage(deg):
    a=math.radians(deg)
    y,z=73-11*math.cos(a)+9*math.sin(a),5+11*math.sin(a)+9*math.cos(a)
    r=math.hypot(y-46,z-26)
    theta=math.atan2(z-26,y-46)-math.acos((16**2+r**2-24.07**2)/(32*r))
    return (46+16*math.cos(theta),26+16*math.sin(theta)),(y,z),math.degrees(theta)
for step in range(1001):
    tip,pin,theta=linkage(step/10)
    assert abs(math.dist(tip,pin)-24.07)<1e-6 and tip[1]>5
# Lift the wing and fixed shell out of the way in the open cutaway.
# The balls remain at their starting positions in both static views.
def mechanism(deg):
    tip,pin,_=linkage(deg)
    def swing(s): return s.rotate((0,73,5),(1,73,5),-deg)
    add('door',swing(panel),'door')
    for ch,x,d in [(5,F-10,1),(6,R+10,-1)]:
        lo,hi=sorted((x-29*d,x-6*d))
        add(f'MG90S_CH{ch}_envelope',box(lo,hi,40,52,20,43),'arm')
        shaft=rod((x-6*d,46,26),(x,46,26),5)
        add(f'output_{ch}',shaft,'arm')
        arm=rod((x,46,26),(x,*tip),2.8).cut(shaft)
        horn=swing(rod((x,62,14),(x,68,14),3))
        link=rod((x+2.4*d,*tip),(x+2.4*d,*pin),1.3)
        for hole in (pin,tip):
            link=link.fuse(rod((x-1.7*d,*hole),(x+2.4*d,*hole),1.3))
        add(f'arm_{ch}',arm.cut(link),'foam')
        add(f'horn_{ch}',horn.cut(link),'wood')
        add(f'link_{ch}',link,'arm')
mechanism(0)
# Reference guides, kept up on the fixed top strip. External bands omitted.
for x in (G,H):
    add('guide_'+str(x),rod((x,-88,96),(x,88,96),5),'wood')
# Wing is a faceted outside envelope. The fold pattern is in the DXF.
wing=cq.Workplane('XZ',origin=(WING,SPAN/2,106)).polyline([(0,0),(0,5),(75,26),(260,5),(300,5),(300,0)]).close().extrude(SPAN)
for side,lo,hi in [('L',-450,-110),('R',110,450)]:
    wing=wing.cut(box(WING+260,WING+301,lo,hi,105,113))
    add('aileron_'+side,box(WING+261,WING+300,lo+1,hi-1,106,111),'wing')
add('wing_envelope',wing,'wing')
add('stabiliser',box(710,860,-215,215,106,111),'tail')
add('elevator',box(861,910,-215,215,106,111),'tail')
def plate(pts):
    return cq.Workplane('XZ',origin=(0,2.5,111)).polyline(pts).close().extrude(5)
fin=[(670,0),(860,0),(860,240),(790,240)]
rudder=[(861,0),(920,55),(920,240),(861,240)]
add('fin',plate(fin),'tail')
add('rudder',plate(rudder),'tail')
add('fin_pad',box(670,710,-8,8,106,111),'foam')
assy.export(str(out/'Birdie-V2.step'))
complete=assy
assy=cq.Assembly(name='V2_open_cutaway')
for part in complete.children:
    if part.name.startswith(('ramp','frame_','wedge_','guide_','ball_')):
        assy.add(part.obj,name=part.name,color=part.color)
mechanism(100)
assy.export(str(out/'Bay-open.step'))
cutaway=assy
assy=complete
# Flat pattern reference. Datum outlines for the tapers include trimming stock.
doc=ezdxf.new('R2010',setup=True)
doc.units=4
for layer,col in [('CUT',7),('MARK',4),('NOTE',3),('DRY_FIT',2)]:
    doc.layers.add(layer,color=col)
m=doc.modelspace()
def path(p,layer='CUT',closed=True):
    m.add_lwpolyline(p,close=closed,dxfattribs={'layer':layer})
def line(a,b):path([a,b],'MARK',False)
def note(x,y,s):m.add_text(s,dxfattribs={'height':6,'layer':'NOTE'}).set_placement((x,y))
def rect(x,y,w,h,label='',layer='CUT'):
    path([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],layer)
    if label:note(x,y+h+4,label)
note(0,1840,'BIRDIE    /    V2 RECONSTRUCTION    /    mm    /    CUT outside lines, MARK folds, DRY_FIT trim stock')
line((0,1805),(100,1805))
note(110,1803,'100 mm scale check')
rect(0,1150,1000,580,'01   WING     1000 x 580     bottom 300 + upper 280 to trim')
line((0,1450),(1000,1450))
line((0,1375),(1000,1375))
for x in (50,610):
    path([(x,1150),(x,1190),(x+340,1190),(x+340,1150)],'MARK',False)
note(30,1455,'LE fold');note(30,1380,'Spar centre');note(405,1180,'Aileron cuts after folding')
for y,side in [(980,'Door side'),(840,'Opposite side')]:
    rect(0,y,880,106,side+'  /  880 x 106 trim at both ends','DRY_FIT')
    for x in (100,600):line((x,y),(x,y+106))
    line((600,y),(860,y+50))
    if y==980:
        rect(A,y+5,B-A,81,'','MARK')
        for x in (G,H):m.add_circle((x,y+96),2.5,dxfattribs={'layer':'MARK'})
        note(205,y+45,'Mark on assembled shell before cutting opening')
for y in (640,450):
    rect(0,y,880,136,'Roof or belly  /  trim to actual shell','DRY_FIT')
    path([(3,y+33),(100,y),(600,y),(860,y+48),(860,y+88),(600,y+136),(100,y+136),(3,y+103)],'MARK')
rect(0,200,430,200,'Tailplane including elevator')
line((0,250),(430,250))
for pts in (fin,rudder):path([(x-190,y+155) for x,y in pts])
note(480,405,'Fin + rudder   /   leave tabs on fin before cutting')
rect(0,0,R-F,137,'Ramp  /  fit to slope','DRY_FIT')
for x in (450,610):rect(x,0,136,96,'Bay frame')
rect(930,910,80,106,'Ply 3 mm')
rect(0,-130,B-A-2,79,'Door  /  use cutout if intact')
for i in range(7):
    y=-135+18*i
    path([(480,y),(480,y+12),(616,y)])
note(480,-153,'Seven ramp wedges')
rect(670,-135,40,16,'Fin pad')
rect(780,0,100,100,'100 x 100 scale check','MARK')
doc.saveas(out/'Birdie-V2.dxf')
print('Arm change',round(abs(linkage(100)[2]-linkage(0)[2]),2),'deg. Band edge allowance',A-G-5,'mm.')
