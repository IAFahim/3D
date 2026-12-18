"""Delta: four-post do-chala homestead. Dimensions in metres; Z-up here, Y-up in export."""
from mesh import Mesh, BASE
import random, json
from math import cos, sin, tau
W,D=3.60,2.70
FLOOR,SILL,HEAD=.51,1.39,2.56
RIDGE,EAVE,RUN=4.74,3.395,2.99
JAMB,LEAF_GAP,HINGE_IN=.705,.0045,.023
HINGE_X, KNUCKLE_R, BORE_R, PIN_R=.693,.009,.0036,.0032
HINGE_HEIGHTS=(.74,1.57,2.27)
POSTS=[-3.54,-1.50,1.50,3.54]
FRONT=-4.235
ROOF=((-RUN,0,EAVE,RIDGE,3.995),(0,RUN,RIDGE,EAVE,3.995),(-4.425,-D,2.895,3.35,3.85))
def height(y):return RIDGE-(RIDGE-EAVE)*abs(y)/RUN
def canopy(y):return 3.35+(y+D)*.455/1.725

def palette(m):
    for key,c in dict(cement='a39989',cap='b7ae9c',post='c0b8a6',edge='948774',
        mortar='ad9177',terra='c27b56',red='b66a49',deep='a76141',fired='c6835c',
        bond='b77551',green='2b4f37',ivy='284833',leaf='2c4e36',rib='325438',
        timber='a25c33',frame='ae6a3d',shade='4e2c17',slat='b07146',dark='703b24',
        panel='a5673c',strip='95512c',slatLight='c4854f',slatDusk='985a37',slatEdge='d39965',pocket='53351f',pull='846547',rafter='694729',iron='463d30').items():
        m.tint(key,c)
    for key,c in dict(roof='686e74',tin='6b7178',zinc='5d636a',fold='7a8087',white='7b838c',light='878e97',medium='777e87',nut='a89776',hinge='766b5f',pin='b99563').items():
        m.tint(key,c,True)

def base(m,lod):
    m.part('Plinth and entry')
    box=m.box
    end=-4.35
    if not lod:
        box(-3.77,3.77,end,2.80,0,.445,'cement')
        box(-3.79,3.79,end,2.82,.445,FLOOR,'cap')
    else:box(-3.79,3.79,end,2.82,0,FLOOR,'cement')
    for i in range(3):
        y=end-.30*(3-i); z=(i+1)*FLOOR/3
        box(-1,1,y,y+.30,0,z,'cement')
        if lod==0:
            box(-1.01,1.01,y-.014,y+.016,z-.035,z+.001,'cap')

def cylinder(m,x,y,z0,z1,r,ink,bore=0.):
    n=8
    ring=lambda radius,z:[(x+radius*cos(tau*i/n),y+radius*sin(tau*i/n),z) for i in range(n)]
    lo,hi=ring(r,z0),ring(r,z1)
    if not bore:
        m.prism(lo,(0,0,z1-z0),ink)
        return
    il,ih=ring(bore,z0),ring(bore,z1)
    for i in range(n):
        j=(i+1)%n
        m.face([lo[i],lo[j],hi[j],hi[i]],ink)
        m.face([il[j],il[i],ih[i],ih[j]],ink)
        m.face([ih[i],hi[i],hi[j],ih[j]],ink)
        m.face([il[j],lo[j],lo[i],il[i]],ink)

def hinge_pin(m,x,y,z):
    steps=[(-.010,.0045),(-.005,.0045),(-.005,PIN_R),(.096,PIN_R),(.096,.0048),(.101,.0048)]
    loops=[[(x+r*cos(tau*i/8),y+r*sin(tau*i/8),z+h) for i in range(8)] for h,r in steps]
    m.face(loops[0][::-1],'pin');m.face(loops[-1],'pin')
    for a,b in zip(loops,loops[1:]):
        for i in range(8):
            j=(i+1)%8
            m.face([a[i],a[j],b[j],b[i]],'pin')

# Facades run left-to-right viewed from outside; v increases inward.
class Wall:
    def __init__(self,m,side,lod):
        self.m,self.lod=m,lod
        self.side=side
        self.long=side%2==0
        self.limit=W if self.long else D
        self.inset=D if self.long else W
        self.rng=random.Random(271+side)
        self.t=.14
    def p(self,u,v,z):
        t=self.inset-v
        return [(u,-t,z),(t,u,z),(-u,t,z),(-t,-u,z)][self.side]
    def b(self,u,v,a,b,c,d,mat):
        p=self.p
        self.m.prism([p(u,a,c),p(v,a,c),p(v,b,c),p(u,b,c)],(0,0,d-c),mat)
    def panel(self,u,v,y,a,b,mat):
        p=self.p
        self.m.face([p(u,y,a),p(v,y,a),p(v,y,b),p(u,y,b)],mat)
    def masonry(self,l,r):
        if not self.lod:
            self.b(l,r,0,self.t,FLOOR,SILL,'mortar')
            if not self.long:l,r=-D,D
            h=(SILL-FLOOR)/10
            for i in range(10):
                z=FLOOR+i*h
                u=l-.121*(i%2)
                while u<r-.01:
                    a,b=max(u,l),min(u+.242,r)
                    if b-a>.014:self.panel(a+.005,b-.005,-.003,z+.005,z+h-.005,self.rng.choice(['terra','red','deep','fired','bond','bond']))
                    u+=.242
        else:self.b(l,r,0,self.t,FLOOR,SILL,'bond')
    def sheet(self,l,r,bottom,top):
        end=top(l),top(r)
        if r-l<.001 or min(end)<bottom-.001:return
        p=self.p
        m=self.m
        m.prism([p(l,0,bottom),p(r,0,bottom),p(r,0,end[1]),p(l,0,end[0])],
              tuple(a-b for a,b in zip(p(0,self.t,0),p(0,0,0))),'green')
        if self.lod==0:
            n=max(1,round((r-l)/.111))
            for k in range(n):
                a=l+(r-l)*k/n;b=l+(r-l)*(k+1)/n;u=(a+b)/2
                for j,t,q,v,mat in [(a,0,u,-.014,'rib'),(u,-.014,b,0,'ivy')]:
                    m.face([p(j,t,bottom),p(q,v,bottom),p(q,v,top(q)),p(j,t,top(j))],mat)
    def window(self,u):
        b=self.b; front=self.panel
        w=.535 if self.long else .606
        l,r=u-w,u+w
        if self.lod==2:
            b(l,r,-.04,self.t,SILL,HEAD,'panel')
            front(u-.033,u+.033,-.045,SILL,HEAD,'dark')
            return
        b(l,l+.07,-.071,self.t,SILL,HEAD,'frame')
        b(r-.07,r,-.071,self.t,SILL,HEAD,'frame')
        b(l+.07,r-.07,-.071,self.t,HEAD-.07,HEAD,'frame')
        b(l+.07,r-.07,-.075,self.t,SILL,SILL+.065,'frame')
        b(u-.036,u+.036,-.067,.066,SILL+.065,HEAD-.07,'frame')
        if self.lod==0:
            pitch=(HEAD-SILL-.135)/8
            for i in range(8):
                z=SILL+.065+i*pitch
                for a,c in [(l+.067,u-.033),(u+.033,r-.067)]:
                    p=self.p
                    self.m.prism([p(a,-.048,z),p(c,-.048,z),p(c,.045,z+pitch*.91),p(a,.045,z+pitch*.91)],(0,0,.019),['slat','slatLight','slat','slatDusk'][(i+(a>=u))%4],{0:'slatEdge'})
        else:
            for a,c in [(l+.07,u-.036),(u+.036,r-.07)]:
                b(a,c,-.021,.026,SILL+.065,HEAD-.07,'panel')
                for i in range(1,8):
                    z=SILL+.065+i*(HEAD-SILL-.135)/8
                    front(a,c,-.027,z,z+.026,'dark')
    def door(self):
        b=self.b
        if self.lod==2:
            b(-.79,.79,-.04,.14,FLOOR,HEAD+.055,'timber')
            self.panel(-.015,.015,-.046,FLOOR,HEAD+.055,'shade')
            return
        b(-.79,-.705,-.067,.14,FLOOR,HEAD+.055,'frame')
        b(.705,.79,-.067,.14,FLOOR,HEAD+.055,'frame')
        b(-.705,.705,-.067,.14,HEAD-.025,HEAD+.055,'frame')
        if not self.lod:
            self.m.part('Surface-mounted jamb hinge plates and fixed knuckles')
            for s in [-1,1]:
                ax=s*HINGE_X;cy=-D+HINGE_IN
                a,c=sorted((s*.703,s*.712))
                u,v=sorted((s*(HINGE_X+.006),s*.705))
                for z in HINGE_HEIGHTS:
                    b(a,c,.002,.054,z-.012,z+.102,'hinge')
                    for zl,zh in [(z,z+.022),(z+.068,z+.090)]:
                        b(u,v,.019,.027,zl+.0007,zh-.0007,'hinge')
                        cylinder(self.m,ax,cy,zl,zh,KNUCKLE_R,'hinge',BORE_R)
            self.m.part('Exposed hinge pins')
            for s in [-1,1]:
                for z in HINGE_HEIGHTS:
                    ax=s*HINGE_X;cy=-D+HINGE_IN
                    hinge_pin(self.m,ax,cy,z)
        for s in (-1,1):
            self.m.part('Door leaf L' if s<0 else 'Door leaf R')
            a,c=sorted((s*(JAMB-.007),s*LEAF_GAP))
            bottom,top=FLOOR+.006,HEAD-.026
            if self.lod==0:
                l,r=sorted((s*.070,s*.166)); zl,zh=1.36,1.53
                b(a,c,-.033,-.017,bottom,top,'timber')
                for u,v in [(a,l),(r,c)]:b(u,v,-.017,.013,bottom,top,'timber')
                b(l,r,-.017,.013,bottom,zl,'panel')
                b(l,r,-.017,.013,zh,top,'panel')
                self.panel(r,l,-.016,zl,zh,'pocket')
                b(l,r,.003,.013,1.491,1.511,'pull')

                for x,y in [(a+(.012 if s>0 else 0),a+.083),(c-.083,c-(.012 if s<0 else 0))]:
                    b(x,y,-.057,-.033,FLOOR+.006,HEAD-.026,'panel')
                for z in (FLOOR+.006,1.44,HEAD-.143):
                    b(a+.083,c-.083,-.057,-.033,z,z+.117,'panel')
                for z0,z1 in [(FLOOR+.123,1.44),(1.557,HEAD-.143)]:
                    for i in range(5):
                        x=a+.09+i*(c-a-.18)/5
                        self.panel(x,x+(c-a-.18)/5-.006,-.035,z0+.012,z1-.012,['timber','strip','panel','timber','strip'][i])
                for z in [1.39,1.57]:
                    b(s*.073-.023,s*.073+.023,-.09,-.055,z,z+.036,'nut')
                b(s*.073-.013,s*.073+.013,-.116,-.09,1.39,1.606,'iron')
                for z in HINGE_HEIGHTS:
                    # Surface strap touches the leaf back, bends toward the barrel,
                    # and joins only the middle, rotating knuckle.
                    u,v=sorted((s*.627,s*.697))
                    b(u,v,.011,.017,z+.025,z+.065,'hinge')
                    u,v=sorted((s*.674,s*.6865))
                    b(u,v,.016,.026,z+.0257,z+.0643,'hinge')
                    cylinder(self.m,s*HINGE_X,-D+HINGE_IN,z+.023,z+.067,KNUCKLE_R,'hinge',BORE_R)
            else:
                b(a,c,-.033,.013,bottom,top,'timber')
    def make(self):
        self.m.part(['Veranda wall','East gable','Courtyard wall','West gable'][self.side])
        l=-self.limit+(0 if self.long else self.t)
        r=-l
        openings=([-2.31,2.31] if self.long else [0.])
        spans=[(u-(.535 if self.long else .606),u+(.535 if self.long else .606),HEAD) for u in openings]
        if self.side==0:
            self.masonry(l,-.79);self.masonry(.79,r)
            self.door()
            self.m.part('Facade infill around door')
            spans.append((-.79,.79,HEAD+.055))
        else:self.masonry(l,r)
        for u in openings:self.window(u)
        spans.sort()
        top=lambda u: height(self.inset if self.long else u)-.042
        if not self.long:
            for s in (-1,1):
                a,b=sorted((s*D,s*(D-self.t)))
                h=height(D)-.042
                self.m.prism([self.p(a,0,h),self.p(b,0,h),self.p(s*(D-self.t),0,top(s*(D-self.t)))], tuple(x-y for x,y in zip(self.p(0,self.t,0),self.p(0,0,0))),'green')
        def fill(a,b,z):
            if a<0<b:
                self.sheet(a,0,z,top);self.sheet(0,b,z,top)
            else:self.sheet(a,b,z,top)
        a=l
        for u,v,z in spans:
            fill(a,u,SILL);fill(u,v,z);a=v
        fill(a,r,SILL)
        if self.lod<2:
            if self.long:
                for u in [l,r]:
                    self.b(u-.024,u+.024,-.036,.017,SILL+.0007,top(u)-.0007,'leaf')

def support(m,x0,x1,ys,setback,depth,ink='rafter'):
    low=[];high=[]
    for y in ys:
        top=height(y)-setback
        low.append(((x0,y,top-depth),(x1,y,top-depth)))
        high.append(((x0,y,top),(x1,y,top)))
    m.face([*low[0],*high[0][::-1]],ink)
    m.face([*high[-1],*low[-1][::-1]],ink)
    for a in range(len(ys)-1):
        b=a+1
        m.face([*low[b],*low[a][::-1]],ink)
        m.face([*high[a],*high[b][::-1]],ink)
        m.face([low[a][0],high[a][0],high[b][0],low[b][0]],ink)
        m.face([high[a][1],low[a][1],low[b][1],high[b][1]],ink)

def porch_beam(m):
    y0,y1=FRONT-.085,FRONT+.085
    m.prism([(-3.81,y0,2.72),(-3.81,y1,2.72),(-3.81,y1,canopy(y1)-.055),
             (-3.81,y0,canopy(y0)-.055)],(7.62,0,0),'rafter')

def roof(m,lod):
    box=m.box
    m.part('Four-post veranda and roof framing')
    for x in POSTS:
        box(x-.076,x+.076,FRONT-.076,FRONT+.076,FLOOR,2.68 if lod==0 else 2.72,'post')
        if not lod:
            box(x-.089,x+.089,FRONT-.084,FRONT+.084,2.68,2.72,'rafter')
    porch_beam(m)
    if lod<2:
        box(-3.81,3.81,-D-.10,-D,3.135,3.23,'rafter')
        for x in POSTS+[0.]:
            m.beam((x,FRONT-.10,canopy(FRONT-.10)-.098),(x,-D,canopy(-D)-.098),.085,.088,'rafter')
        # Bearing plate is behind the siding. Front rafter tails are stopped
        # before the lower canopy; the upper skin still overhangs the full width.
        m.part('Main gable rafters, trimmed above separate veranda')
        for x in [-3.89,-1.80,0.,1.80,3.89]:
            support(m,x-.039,x+.039,[-2.69,0.,2.935],.054,.100)
        m.part('Main gable purlins, all behind canopy plane')
        for y in (-2.623,-1.35,0.,1.35,2.623):
            support(m,-3.96,3.96,([-.066,0.,.066] if y==0 else [y-.048,y+.048]),.154,.075)
    m.part('Folded zinc: main pitches and lean-to')
    for y0,y1,h0,h1,w in ROOF:
        lean=y1==-D
        # The shared median is a mated interface, not two coincident endcaps.
        omit=(0,) if y1==0 else ((2,) if y0==0 else ())
        m.prism([(-w,y0,h0),(w,y0,h0),(w,y1,h1),(-w,y1,h1)],(0,0,-.054),
                'white' if lean else 'roof',omit_sides=omit)
        if not lod:
            n=round(w*2/.109)
            for i in range(n):
                x=-w+2*w*i/n
                a=x+w/n;b=x+2*w/n
                for l,r,lift,rise,k in [(x,a,0,.014,'tin'),(a,b,.014,0,'zinc')]:
                    if lean:k='light' if k=='tin' else 'medium'
                    m.face([(l,y0,h0+lift),(r,y0,h0+rise),(r,y1,h1+rise),(l,y1,h1+lift)],k)
                for y,h,order in [(y0,h0,1),(y1,h1,-1)]:
                    if y==0: continue
                    m.face([(x,y,h),(b,y,h),(a,y,h+.014)][::order],'tin')
        if lod<2 and lean:
            for s in (-1,1):
                m.beam((s*w,y0,h0-.026),(s*w,y1,h1-.026),.044,.086,'zinc')
    if lod<2:
        for s in (-1,1):
            x=s*ROOF[0][-1]
            support(m,x-.022,x+.022,[-RUN+.0007,0,RUN-.0007],-.010,.081,'zinc')
    for s in (-1,1):
        y=s*.102
        m.prism([(-4.009,0,RIDGE+.044),(4.009,0,RIDGE+.044),(4.009,y,height(y)+.027),(-4.009,y,height(y)+.027)],(0,0,-.03),'fold')

def collider(m):
    base(m,3)
    m.part('Shell with passable portal')
    b=m.box
    b(-W,W,2.56,D,FLOOR,height(D),'cement')
    for s in [-1,1]:
        b(*sorted((s*.704,s*W)),-D,-D+.14,FLOOR,height(D),'cement')
        b(*sorted((s*(W-.14),s*W)),-D+.14,D-.14,FLOOR,height(D),'cement')
    b(-.704,.704,-D,-D+.14,HEAD-.025,height(D),'cement')
    m.part('Infill to underside of both gable slopes')
    for s in [-1,1]:
        for a,c in [(-D+.14,0),(0,D-.14)]:
            low=height(D)
            m.prism([(s*W,a,low),(s*W,c,low),(s*W,c,height(c)-.062),(s*W,a,height(a)-.062)],(-s*.14,0,0),'cement')
        for a,c in [(-D,-D+.14),(D-.14,D)]:
            ai=a if abs(a)<abs(c) else c
            m.prism([(s*W,a,height(D)),(s*W,c,height(D)),(s*W,ai,height(ai)-.018)],(-s*.14,0,0),'cement')
    for s in [-1,1]:
        m.part('Door leaf L' if s<0 else 'Door leaf R')
        b(*sorted((s*(JAMB-.007),s*LEAF_GAP)),-D-.033,-D+.013,FLOOR+.006,HEAD-.026,'cement')
        b(*sorted((s*(JAMB-.007),s*(LEAF_GAP+.012))),-D-.057,-D-.033,FLOOR+.006,HEAD-.026,'cement')
    m.part('Posts, veranda beam and roof')
    for x in POSTS:b(x-.076,x+.076,FRONT-.076,FRONT+.076,FLOOR,2.72,'cement')
    porch_beam(m)
    for y0,y1,h0,h1,w in ROOF:
        omit=(0,) if y1==0 else ((2,) if y0==0 else ())
        m.prism([(-w,y0,h0),(w,y0,h0),(w,y1,h1),(-w,y1,h1)],(0,0,-.08),'cement',omit_sides=omit)

if __name__=='__main__':
    for lod in range(4):
        m=Mesh();palette(m)
        if lod==3:collider(m)
        else:
            base(m,lod)
            for side in range(4):Wall(m,side,lod).make()
            roof(m,lod)
        m.write(f'LOD{lod}' if lod<3 else 'collision')
    rig=dict(units='metres, Blender X right, Y toward back, Z up; GLB x,z,-y',
        illumination=dict(sky=[.54,.57,.6],lights=[
          dict(directionToLight=[-5,-3,8],angle=17,energy=1.65,color=[1,.90,.79]),
          dict(directionToLight=[5,2,4],angle=30,energy=.79,color=[.84,.92,1]),
          dict(directionToLight=[1,-10,1],angle=42,energy=1.20,color=[1,.92,.82])]),
        orthographic={},orbit=dict(target=[0,-.83,2.13],span=12.0,size=[464,336],frames=48,elevation=18),
        impostor=dict(target=[0,-.83,2.13],span=12.,size=[256,256],frames=16,elevation=13,highElevation=55))
    rig['doors']=dict(axisX=HINGE_X,axisAuthorY=-D+HINGE_IN,hardwareZ=list(HINGE_HEIGHTS))
    for name,eye,target in [('front',[0,-22,2.40],[0,0,2.40]),('right',[22,-1.13,2.4],[0,-1.13,2.4]),('top',[0,-1.13,22],[0,-1.13,0])]:
        rig['orthographic'][name]=dict(eye=eye,target=target,span=9.,size=[810,810])
    (BASE/'cameras.json').write_text(json.dumps(rig,indent=2)+'\n')
