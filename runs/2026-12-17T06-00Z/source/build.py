"""Parametric courtyard-room study. All measurements are in metres; +Y is inland."""
from mesh import Mesh, BASE
from math import sin,cos,pi
import json
import random

F=.525
E=4.177
K=.4565
J=-1.27
W=3.95
INNER=W-.24
D=2.5
XH=.483
YH=-1.075
PILLARS=[-3.835,-1.305,1.305,3.835]
def soffit(y):return E-K*abs(y)
def ink(m):
    paints=dict(earth='de9e46',ochre='e6a44f',sill='c38240',corn='d69845',brick='954b29',
        brick2='a8502b',brick3='80422a',brick4='9e4d32',joint='7b5141',edge='b96b48',
        wood='78421f',rose='623018',cedar='905631',char='4d2817',teal='286c68',deep='194c49',
        wdw='1d6561',rail='3a817c',palm='235a54',slat='27726d',slat2='286360',
        steel='66696e',rib='868789',zinc='585b60',cool='6a6c6d',metal='828589',south='464749',south2='505153',south3='48494b',glint='727777',southflat='515457',
        patina='a79a60',brass='7b764b',gap='1d2d25',panel='236361',glass='277871',wax='46918b',
        floor='b7653b',straw='b5763e',apron='a66646',field='347f7c',board='358280',stile='398e88',bevel='163d3a')
    for name,rgb in paints.items():m.tint(name,rgb,name in ['steel','rib','zinc','metal','cool','patina','south','south2','south3','glint','southflat'])
def foundations(m,l):
    m.part('Burnt brick plinth and terracotta wearing surface')
    b=m.box; rng=random.Random(604)
    def face(axis,sign,a,b,y,z,t,c):
        x=[(a,y,z),(b,y,z),(b,y,t),(a,y,t)]
        if axis=='y': x=[(y,u,k) for u,y,k in x]
        m.face(x if (axis=='x')==(sign<0) else x[::-1],c)
    def wall(axis,sign,a,b,y,z,t,num):
        # Brick bond is a continuous multicolour surface of the plinth itself.
        # There is no internal backing, no overlays, and no per-brick box.
        count=round((b-a)/.23); pitch=(b-a)/count
        for k in range(num):
            bottom=z+(t-z)*k/num;top=z+(t-z)*(k+1)/num
            face(axis,sign,a,b,y,bottom,bottom+.011,'joint')
            start=a
            for i in range(count+(k%2)):
                end=min(a+(i+1-.5*(k%2))*pitch,b)
                v=end-.009 if end<b else end
                face(axis,sign,start,v,y,bottom+.011,top,rng.choice(['brick','brick','brick2','brick3','brick4']))
                if v<end:face(axis,sign,v,end,y,bottom+.011,top,'joint')
                start=end
            assert abs(start-b)<1e-6
    def sheet(x,y,z,t,h,c,reverse=False):
        pts=[(x,z,h),(y,z,h),(y,t,h),(x,t,h)]
        m.face(pts[::-1] if reverse else pts,c)
    if l:b(-4,4,-2.5,2.5,0,F-.05,'brick')
    else:
        for s in [-1,1]:
            wall('x',s,-4,4,2.5*s,0,F-.05,6)
            wall('y',s,-2.5,2.5,4*s,0,F-.05,6)
        sheet(-4,4,-2.5,2.5,F-.05,'brick')
        sheet(-4,4,-2.5,2.5,0,'brick',True)
    b(-4,4,-2.5,2.5,F-.05,F,'edge')
    m.part('Three entry rises')
    for i in range(3):
        y=-3.4+.3*i; top=(i+1)*.175
        if l:b(-.63,.63,y,y+.30,0,top,'brick');continue
        wall('x',-1,-.63,.63,y,0,top,2*(i+1))
        for s in [-1,1]:wall('y',s,y,y+.3,.63*s,0,top,2*(i+1))
        face('x',1,-.63,.63,y+.3,0,top,'brick')
        sheet(-.63,.63,y,y+.3,0,'brick',True)
        sheet(-.63,.63,y,y+.026,top,'edge')
        for k in range(6):
            a=-.63+.21*k; x=a+.21
            sheet(a,x-.009,y+.026,y+.3,top,['brick','brick2','brick4'][k%3])
            sheet(x-.009,x,y+.026,y+.3,top,'joint')
        b(-.631,.631,y-.009,y,top-.024,top,'edge')

def wall(m,l,side,sign,openings):
    # Coordinate d is measured inland from the street face of each wall.
    origin=sign*(W if side else (D if sign>0 else -J))
    def pt(u,d,z):
        a=origin-d*sign
        return (a,u,z) if side else (u,a,z)
    def box(u,v,d,e,z,t,c):
        x,y,_=pt(u,d,z);X,Y,_=pt(v,e,t)
        m.box(min(x,X),max(x,X),min(y,Y),max(y,Y),z,t,c)
    ht=soffit(D) if side else min(soffit(origin),soffit(origin-sign*.24))
    first,last=(J,D) if side else (-INNER,INNER)
    title=['Front','Rear'][sign>0] if not side else ['West','East'][sign>0]
    m.part(title+' earthen masonry')
    def strip(a,b,z,t):
        if t-z<=1e-8:return
        if z==F and l==0:
            box(a,b,0,.24,z,z+.087,'sill')
            z+=.087
        box(a,b,0,.24,z,t,'ochre' if side else 'earth')
    seat=.15; rise=.16
    cursor=first
    for center,width,h0,h1 in openings:
        u=center-width/2; v=u+width
        if l:
            strip(cursor,u,F,ht);strip(u,v,F,h0);strip(u,v,h1,ht);cursor=v
            continue
        # Leave a through-wall seat for the flush plaster-faced header,
        # bearing on 150 mm of each jamb, rather than a surface trim.
        strip(cursor,u-seat,F,ht)
        strip(u-seat,u,F,h1)
        strip(u,v,F,h0)
        strip(v,v+seat,F,h1)
        strip(u-seat,v+seat,h1+rise,ht)
        cursor=v+seat
    strip(cursor,last,F,ht)
    if side:
        def wedge(a,b,z):
            p=[(a,z),(b,z),(b,soffit(b)),(a,soffit(a))]
            shape=[pt(q,0,t) for k,(q,t) in enumerate(p) if k<2 or t>z+1e-8]
            m.prism(shape,(-sign*.24,0,0),'ochre')
        wedge(J,0,ht);wedge(0,D,ht)
    else:
        # Complete the splayed head to the underside of the pitched roof.
        outer=origin;inner=origin-.24*sign
        if soffit(inner)>ht:
            m.prism([(-INNER,outer,ht),(-INNER,inner,ht),(-INNER,inner,soffit(inner))],(2*INNER,0,0),'earth')
    for index,(center,width,h0,h1) in enumerate(openings):
        if h0==F: continue
        m.part(title+' louver '+str(index+1))
        a=center-width/2;b=center+width/2
        if l==3:
            box(a,b,0,.24,h0,h1,'deep');continue
        if l==2:
            box(a,b,-.015,.06,h0,h1,'wdw');continue
        frame=.055
        box(a,b,-.022,.21,h0,h0+frame,'rail')
        box(a,b,-.022,.21,h1-frame,h1,'deep')
        for u in [a,b-frame]:box(u,u+frame,-.022,.21,h0+frame,h1-frame,'teal')
        box(center-.018,center+.018,-.003,.022,h0+frame,h1-frame,'deep')
        if l==1:
            box(a+frame,b-frame,.023,.058,h0+frame,h1-frame,'slat2');continue
        step=(h1-h0-2*frame)/10
        for k in range(10):
            low=h0+frame+k*step
            p=[pt(a+frame,d,low+z) for d,z in [(.023,0),(.137,step-.018),(.137,step),(.023,.018)]]
            m.prism(p,(0,width-2*frame,0) if side else (width-2*frame,0,0),'slat' if k%2==0 else 'slat2')
        box(center-.021,center+.021,.137,.163,h0+frame,h1-frame,'palm')
        # Chamfered drip. The outer lip is lower than the inside ledge.
        p=[pt(a,d,h0+z) for d,z in [(-.075,-.045),(0,-.045),(0,-.004),(-.075,-.016)]]
        m.prism(p,(0,width,0) if side else (width,0,0),'straw')
        box(a-seat,b+seat,0,.24,h1,h1+rise,'ochre' if side else 'earth')
def door(m,l):
    b=m.box
    m.part('Timber jambs and head')
    for x in [-.59,.52]:b(x,x+.07,J-.02,J+.24,F,2.62,'deep')
    b(-.59,.59,J-.02,J+.24,2.62,2.68,'teal')
    # Rebate fixed on the exterior. Closes the jamb seam but never crosses
    # an inward 90 degree sweep, including around the farther hinge corner.
    m.part('Exterior rebated door stops')
    for s in [-1,1]:
        b(*sorted((s*.493,s*.52)),YH-.086,YH-.042,F,2.62,'deep')
    if l==0:
        m.part('Plastered door lintel')
        b(-.74,.74,J,J+.24,2.68,2.84,'earth')
    for s,tag in [(-1,'West'),(1,'East')]:
        m.part(tag+' entry')
        def part(a,c,d,e,z,t,col):b(*sorted((a*s,c*s)),YH+d,YH+e,z,t,col)
        if l==0:
            part(.003,.502,-.010,.012,F+.009,2.613,'panel')
            side=((.004,.013,.040),(.013,.091,.040),(.427,.435,.040),(.435,.501,.027))
            boards=((.671,1.525),(1.671,2.457))
            rails=((F+.010,.671),(1.525,1.671),(2.457,2.612))
            for hand in [-1,1]:
                def overlay(a,c,d,e,z,t,col):
                    part(a,c,*sorted((hand*d,hand*e)),z,t,col)
                for a,c,d in side:
                    overlay(a,c,.010 if hand<0 else .012,d,F+.010,2.612,'deep' if a<.01 else 'stile')
                for z,t in rails:
                    overlay(.091,.427,.010 if hand<0 else .012,.040,z,t,'stile')
                for z,t in boards:
                    overlay(.091,.427,.010 if hand<0 else .012,.022,z,t,'board')
                    # Genuine sloping mouldings, held inside the existing swing envelope.
                    for edge,inside in [(.091,.112),(.427,.407)]:
                        section=[(s*x,YH+hand*d,z) for x,d in [(edge,.022),(edge,.040),(inside,.022)]]
                        m.prism(section,(0,0,t-z),'bevel')
                    for a in [.168,.252,.336]:
                        # Narrow flush-toned joint between the painted panel boards.
                        overlay(a,a+.008,.022,.023,z+.012,t-.012,'deep')
        else:
            col='teal' if l==3 else 'field'
            part(.003,.435,-.040,.040,F+.009,2.613,col)
            part(.435,.502,-.027,.027,F+.009,2.613,col)
        if l==0:
            for bottom,top in [(F,F+.009),(2.613,2.62)]:
                ring=[(s*XH+.011*cos(i*pi/6),YH+.011*sin(i*pi/6),bottom) for i in range(12)]
                m.prism(ring,(0,0,top-bottom),'char')
        # Low-detail visual variants omit handles. Collision carries the
        # matching rigid convex envelope, including the brass mount.
        if l not in [0,3]:continue
        xc,zc,rx,rz,tube=.113,1.628,.056,.053,.006
        for hand in [-1,1]:
            def mount(a,c,d,e,z,t,col):
                part(a,c,*sorted((hand*d,hand*e)),z,t,col)
            if l==3:
                mount(xc-rx-tube,xc+rx+tube,.040,.068,zc-rz-tube,zc+rz+tube,'patina')
                continue
            mount(xc-.018,xc+.018,.040,.060,1.650,1.669,'brass')
            mount(xc-.011,xc+.011,.060,.066,1.661,1.686,'brass')
            def bead(i,j):
                t=i*pi/6;q=j*pi/3
                return (s*(xc+(rx+tube*cos(q))*cos(t)),
                    YH+hand*(.062+tube*sin(q)),zc+(rz+tube*cos(q))*sin(t))
            for i in range(12):
                for j in range(6):
                    a,c,d,e=bead(i,j),bead(i+1,j),bead(i+1,j+1),bead(i,j+1)

                    for tri in [[a,c,d],[a,d,e]]:
                        m.face(tri if s*hand<0 else tri[::-1],'patina')
def supporting(m,l):
    b=m.box
    m.part('Four sal veranda posts')
    for x in PILLARS:
        b(x-.092,x+.092,-2.493,-2.309,F,2.778,'wood')
    m.part('Veranda beam and cut rafters')
    # Full-width beveled beam bears each post and rises to roof soffit.
    edges=[(-2.50,2.778),(-2.30,2.778),(-2.30,soffit(-2.30)),(-2.50,soffit(-2.50))]
    m.prism([(-W,a,z) for a,z in edges],(2*W,0,0),'wood')
    m.part('Porch cheek beams and infill')
    # Both cheek beams bear between the post beam and earthen side walls.
    for sign in [-1,1]:
        points=[(-2.30,2.96),(J,2.96),(J,soffit(J)),(-2.30,soffit(-2.30))]
        m.prism([(sign*W,y,z) for y,z in points],(-sign*.24,0,0),'ochre')
        b(*sorted((sign*W,sign*INNER)),-2.30,J,2.81,2.96,'wood')
    if l>1:return
    # Five common rafters bearing into opposing walls and collar ties.
    m.part('Interior timberwork')
    for x in [-3.32,-1.66,0,1.66,3.32]:
        for a,c in [(J+.24,0),(0,D-.24),(-2.30,J)]:
            p=[(x-.045,y,soffit(y)+q) for y,q in [(a,-.13),(c,-.13),(c,0),(a,0)]]
            m.prism(p,(.09,0,0),'cedar')
        # Cheek-mounted collar bears on both rafters, never cuts a common.
        a,b1=J+.24,1.165
        z=soffit(1.03)-.078
        b(x+.045,x+.115,a,b1,z-.10,z,'wood')
    # Cantilever lath ends on side façades.
    m.part('Slope-seated barge laths')
    for sign in [-1,1]:
        for y in [-2.435,-1.225,0,1.225,2.435]:
            a,c=y-.045,y+.045
            # Split the central member where its roof slope changes sign.
            for left,right in ([(a,0),(0,c)] if a<0<c else [(a,c)]):
                profile=[(sign*3.95,u,soffit(u)+v) for u,v in [(left,-.13),(right,-.13),(right,0),(left,0)]]
                m.prism(profile,(sign*.29,0,0),'cedar')
def roof(m,l):
    m.part('Corrugated tin pitches')
    # Continuous roof sheet over same underside; shared ridge-cap seam, no doubled faces.
    for s in (-1,1):
        edge=2.8*s
        if l:
            m.prism([(-4.30,.088*s,soffit(.088)),(4.30,.088*s,soffit(.088)),(4.30,edge,soffit(edge)),(-4.30,edge,soffit(edge))],(0,0,.055),'steel' if s>0 else 'southflat')
            continue
        def point(x,y,d=0):return (x,y,soffit(y)+d)
        a=.088*s
        def skin(p,c,side):
            import numpy as np
            q=np.array(p)
            if np.dot(np.cross(q[1]-q[0],q[2]-q[0]),side)<0:q=q[::-1]
            m.face(q,c)
        for i in range(86):
            x=-4.30+i*.10
            for u,v,low,high,c in [(x,x+.032,.045,.062,'rib'),(x+.032,x+.10,.062,.045,['steel','cool','steel','zinc','steel'][i%5])]:
                if s<0:c={'rib':'glint','steel':'south','cool':'south2','zinc':'south3'}[c]
                skin([point(u,a,low),point(v,a,high),point(v,edge,high),point(u,edge,low)],c,[0,0,1])
                skin([point(u,edge),point(v,edge),point(v,edge,high),point(u,edge,low)],'zinc',[0,s,0])
                skin([point(u,a),point(v,a),point(v,a,high),point(u,a,low)],'zinc',[0,-s,0])
                skin([point(u,a),point(v,a),point(v,edge),point(u,edge)],'steel',[0,0,-1])
        # Ridge cap replaces the corrugations on its span down to the soffit.
        for sign in [-1,1]:
            x=4.30*sign
            skin([point(x,a),point(x,edge),point(x,edge,.045),point(x,a,.045)],'metal',[sign,0,0])
    m.part('Folded ridge and barge trim')
    # The narrow folded ridge bears on both sheet crowns.
    for s in [-1,1]:
        cap=0
        m.prism([(-4.30,0,E+cap),(4.30,0,E+cap),(4.30,.088*s,soffit(.088)+cap),(-4.30,.088*s,soffit(.088)+cap)],(0,0,.11-cap),'rib')
        for j in [-1,1]:
            a=0;c=2.8*s
            p=[(4.30*j,y,soffit(y)+d) for y,d in [(a,-.072),(c,-.072),(c,.046),(a,.046)]]
            m.prism(p,(j*.020,0,0),'metal')
def build(l):
    m=Mesh();ink(m)
    foundations(m,l)
    for side in [False,True]:
        for sign in [-1,1]:
            op=[(.50,.98,1.33,2.54)] if side else [(-2.46,.87,1.32,2.48),(2.46,.87,1.32,2.48)]
            if not side and sign<0:op.insert(1,(0.,1.18,F,2.68))
            wall(m,l,side,sign,op)
    door(m,l)
    supporting(m,l)
    roof(m,l)
    m.write('collision' if l==3 else 'LOD'+str(l))
if __name__=='__main__':
    for i in range(4):build(i)
    z=200/72
    angles={'front':([0,-20,z],[0,0,z]),'right':([20,0,z],[0,0,z]),'top':([0,0,20],[0,0,0])}
    cameras=dict(units='metres; Blender X right, Y rear, Z up. glTF [X,Z,-Y].',
        illumination=dict(sky=[.65,.65,.64],lights=[
        dict(directionToLight=[-3.6,6.8,6.4],angle=23,energy=2.75,color=[1,.96,.90]),
        dict(directionToLight=[6,-2,4],angle=28,energy=.89,color=[1.,.96,.90]),
        dict(directionToLight=[1,-8,2],angle=45,energy=1.35,color=[1,.96,.89])]),
        orthographic={k:dict(eye=v[0],target=v[1],span=12,size=[864,648]) for k,v in angles.items()},
        orbit=dict(target=[0,0,1.95],span=11.7,size=[448,336],frames=48,elevation=21),
        impostor=dict(target=[0,0,1.95],span=11.7,size=[208,208],frames=16,elevation=15,highElevation=55),
        entryTiming=dict(editFPS=24,editStartFrame=1,gltfKeysPerSecond=96,duration=2.0),
        doors=[dict(name=t+' entry',pivot=[s*XH,F,-YH],degreesOpenY=-s*90) for s,t in [(-1,'West'),(1,'East')]])
    (BASE/'cameras.json').write_text(json.dumps(cameras,indent=2)+'\n')
    from doors import actuate
    actuate('LOD0.glb','interactive.glb')
    actuate('collision.glb','interactive-collision.glb')
