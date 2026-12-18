"""Parametric shop + upstairs house. All dimensions in metres; XY plan from left street corner."""
import json, math
from compact import compact
import numpy as np
from mesh import Mesh,BASE

INK={
    'brick':'b75a40','brickEdge':'a65038','joint':'da9b74','arch':'ca6f4b','archDark':'99432c',
    'cream':'ecd5b4','cap':'f2dfc3','shade':'be997a','floor':'bb9878','tile':'bc9b79',
    'parapet':'edd6b4','roof':'cdbda6','court':'95705c',
    'bottle':'204d39','moss':'305d43','frame':'123624','bluegreen':'245139','deep':'163223',
    'black':'142720','shine':'558060','copper':'aa7944','sill':'e3c6a0',
    'bench':'986543','top':'be8963','drawer':'734932','iron':'244638','hand':'8c552b',
    'door':'244933','brass':'bd904e','inside':'704632'}
CLIMB=3.2/18.
ORIGIN=np.array([3,5,0])
FACE={'S':([0,0,0],[1,0,0],[0,1,0]),'E':([6,0,0],[0,1,0],[-1,0,0]),
      'W':([0,10,0],[0,-1,0],[1,0,0]),'N':([6,10,0],[-1,0,0],[0,-1,0])}
A=1.44; T=.27; B=round(A+17*T,4)
WELL=(2,4,4.95,6.95)
def bottom(x,y):return 6.45+.011*(5.84-x)+.007*abs(9.66-y)

class House:
    def __init__(self,lod):
        self.m=Mesh()
        for n,k in INK.items():self.m.tint(n,k,n in ('brass','iron'))
        self.lod=lod
        self.close=lod==0;self.medium=lod<=1;self.visual=lod<3
        self.moving=[]
        self.rectangles=[]
    def part(self,label):
        self.m.part(label)
        self.label=label
    def box(self,x,X,y,Y,z,Z,ink):
        v=[x,X,y,Y,z,Z]
        self.rectangles.append((self.label,np.round(v,6)))
        self.m.box(x-3,X-3,y-5,Y-5,z,Z,ink)
    def local(self,wall):
        self.wall=wall
        p,u,v=FACE[wall];self.p=np.array(p);self.u=np.array(u);self.v=np.array(v)
    def xyz(self,a,d,z):return self.p+self.u*a+self.v*d+np.array([0.,0.,z])
    def block(self,a,b,d,e,z,Z,k):
        x,y,_=self.xyz(a,d,z);X,Y,_=self.xyz(b,e,Z)
        self.box(min(x,X),max(x,X),min(y,Y),max(y,Y),z,Z,k)
    def panel(self,coords,d,e,k):
        poly=[self.xyz(a,d,z)-ORIGIN for a,z in coords]
        self.m.prism(poly,self.v*(e-d),k)
    def wall_strip(self,wall,a,b,z,Z,openings):
        self.local(wall)
        cursor=a
        for x,X,sill,head in sorted(openings):
            assert x>=cursor and X<=b and sill>=z and head<=Z
            if x>cursor:self.block(cursor,x,0,.2,z,Z,'brick')
            if sill>z:self.block(x,X,0,.2,z,sill,'brick')
            if head<Z:self.block(x,X,0,.2,head,Z,'brick')
            cursor=X
        if b>cursor:self.block(cursor,b,0,.2,z,Z,'brick')
    def band(self,z,Z,t,ink,lo=.20):
        box=self.box
        box(-t,6+t,-t,lo,z,Z,ink)
        box(-t,6+t,10-lo,10+t,z,Z,ink)
        box(-t,lo,lo,10-lo,z,Z,ink)
        if z>=6.35 and z<6.59:
            box(6-lo,6+t,lo,9.59,z,Z,ink)
            box(6-lo,6+t,9.73,10-lo,z,Z,ink)

        else:box(6-lo,6+t,lo,10-lo,z,Z,ink)
    def arch(self,a,b,z):
        # Gentle segmental brick header above the square frame.
        c=(a+b)*.5; r=(b-a)*.5+.057
        steps=13 if self.close else 1
        def shape(t,upper):
            return (c+(r+upper*.06)*t,z+.104*(1-t*t)+upper*.215)
        self.panel([(a-.057,z-.012),(b+.057,z-.012),(b+.057,z),(a-.057,z)],-.038,0,'archDark')
        if not self.close:
            self.block(a-.09,b+.09,-.045,0,z,z+.28,'arch')
            return
        for i in range(steps):
            p=-1+2*i/steps;q=p+2/steps
            aa,bb,cc,dd=shape(p,0),shape(q,0),shape(q,1),shape(p,1)
            front=[self.xyz(u,-.048,h)-ORIGIN for u,h in [aa,bb,cc,dd]]
            back=[p+.048*self.v for p in front]
            shade=('archDark','arch','brickEdge','arch')[i%4]
            if i:
                left0=front[0]+.071*(front[1]-front[0])
                left1=front[3]+.071*(front[2]-front[3])
                self.m.face([front[0],left0,left1,front[3]],'joint')
                self.m.face([left0,front[1],front[2],left1],shade)
            else:self.m.face(front,shade)
            for k in ([0,2]+([3] if i==0 else [])+([1] if i+1==steps else [])):
                j=(k+1)%4
                self.m.face([front[k],back[k],back[j],front[j]],'archDark')
    def shutters(self,label,wall,a,b,z,Z,french=False):
        block=self.block
        self.local(wall)
        self.part(label+' • jambs')
        j=.077
        if self.medium:
            self.arch(a,b,Z+.012)
            block(a,a+j,.03,.16,z,Z,'frame');block(b-j,b,.03,.16,z,Z,'frame')
            block(a+j,b-j,.03,.16,Z-j,Z,'frame')
            if not french:
                block(a+j,b-j,.03,.16,z,z+j,'frame')
                block(a-.075,b+.075,-.104,0,z-.075,z+.025,'sill')
        if not self.medium:
            block(a,b,.055,.118,z,Z,'bottle')
            if self.visual:
                block((a+b)/2-.018,(a+b)/2+.018,.035,.055,z,Z,'frame')
                if not french:block(a-.075,b+.075,-.104,0,z-.075,z+.025,'sill')
            return
        lower=z+(.008 if french else j+.004)
        upper=Z-j-.004;mid=(a+b)*.5
        for side,(x,X) in enumerate([(a+j+.005,mid-.005),(mid+.005,b-j-.005)]):
            px=X-.012 if side else x+.012
            self.part(label+(' • right pivot' if side else ' • left pivot'))
            for base,lift in [(z if french else z+j,lower),(upper,Z-j)]:
                self.bearing(px,.130,base,lift,.005)
            self.part(label+(' • left' if not side else ' • right'))
            self.moving.append(dict(name=self.label,axis=(self.xyz(px,.130,lower)-ORIGIN).tolist(),
                angleDegrees=-90 if side else 90,into='room',width=round(X-x,4)))
            if not self.close:
                block(x,X,.084,.136,lower,upper,'bottle')
                block(x+.05,X-.05,.06,.084,upper-1.28,upper-.07,'moss')
                continue
            left=x+.072;right=X-.072
            block(x,left,.082,.136,lower,upper,'bottle');block(right,X,.082,.136,lower,upper,'bottle')
            vent=upper-(1.29 if french else 1.32)
            block(left,right,.082,.136,upper-.074,upper,'bottle')
            block(left,right,.082,.136,lower,vent,'bottle')
            if french:
                for u in [left+.028,right-.048]:
                    block(u,u+.020,.065,.082,lower+.08,vent-.05,'frame')
                for h in [lower+.08,vent-.078]:
                    block(left+.048,right-.048,.065,.082,h,h+.028,'frame')
            # Inclined blades with a genuine through-air path, secured in the two stiles.
            pitch=(upper-.074-vent)/14
            for n in range(14):
                h=vent+n*pitch
                section=[(.066,h+.001),(.136,h+pitch-.001),(.066,h+.023)]
                rails=[[self.xyz(u,d,y)-ORIGIN for d,y in section] for u in (left,right)]
                for i in range(3):
                    k=(i+1)%3
                    self.m.face([rails[0][i],rails[0][k],rails[1][k],rails[1][i]],
                                'moss' if i==1 else 'bluegreen' if i==2 else 'bottle')
            if french:
                u=left-.039 if side else right+.039
                block(u-.012,u+.012,.136,.17,lower+.936,lower+1.01,'brass')
    def outer(self,up):
        f=3.35 if up else .15
        top=6.28 if up else 3.15
        self.part(('Home' if up else 'Shop')+' • masonry')
        ground=[(.50,3.97,.15,2.55),(4.37,5.5,.15,2.55)]
        bay=[(.87,2.43,3.35,5.79),(3.62,5.18,3.35,5.79)]
        rear=[(1.06,2.40,f+.86,f+2.48),(3.58,4.92,f+.86,f+2.48)]
        east=[(7.53,8.80,f+.86,f+2.48)]
        west=[(1.18,2.52,f+.86,f+2.48),(7.43,8.77,f+.86,f+2.48)]
        self.wall_strip('S',0,6,f,top,bay if up else ground)
        self.wall_strip('E',.2,9.8,f,top,east)
        self.wall_strip('N',0,6,f,top,rear)
        self.wall_strip('W',.2,9.8,f,top,west)
        if self.medium:
            for x in [-.025,5.54]:
                self.box(x,x+.485,-.04,0,f,top,'brick')
            for x in [-.04,6.]:
                self.box(x,x+.04,0,.47,f,top,'brick')
        for w,openings in [('S',bay if up else []),('E',east),('W',west),('N',rear)]:
            for i,(a,b,z,Z) in enumerate(openings):
                self.shutters(('Home' if up else 'Shop')+' '+w+str(i+1),w,a,b,z,Z,w=='S')
    def bearing(self,u,v,low,high,radius):
        # Unexposed axial sockets above and below the leaf terminate on solid rails.
        count=6 if self.close else 3
        ring=[np.array([math.cos(t),math.sin(t),0])*radius for t in np.arange(count)*(2*np.pi/count)]
        base=self.xyz(u,v,low)-ORIGIN;tip=self.xyz(u,v,high)-ORIGIN
        for r,s in zip(ring,ring[1:]+ring[:1]):
            self.m.face([base+r,base+s,tip+s,tip+r],'brass')
    def entrance(self):
        b=self.box
        self.part('Entry casing')
        if self.visual:
            b(.460,4.02,-.061,0,2.55,2.745,'sill')
            b(4.328,5.54,-.059,0,2.55,2.745,'arch')
        b(4.37,4.435,.035,.175,.15,2.55,'frame')
        b(5.435,5.50,.035,.175,.15,2.55,'frame')
        b(4.435,5.435,.035,.175,2.475,2.55,'frame')
        self.local('S')
        for lo,hi in [(.15,.16),(2.47,2.475)]:self.bearing(5.416,.138,lo,hi,.007)
        self.part('Stair door')
        self.moving.append(dict(name=self.label,axis=[5.416-3,.138-5,.16],angleDegrees=-90,into='lobby',width=.99))
        b(4.44,5.43,.084,.146,.16,2.47,'door')
        if self.close:
            for x in [4.55,4.98]:
                for u,v in [(.30,.88),(1.005,2.035),(2.15,2.37)]:
                    b(x,x+.34,.066,.084,u,v,'frame')
                    b(x+.03,x+.31,.055,.066,u+.03,v-.03,'bottle')
            for y,Y,k in [(.043,.084,'brass'),(.146,.187,'brass')]:
                b(4.486,4.518,y,Y,1.09,1.13,k)
            for y,Y in [(.022,.043),(.187,.208)]:
                b(4.477,4.571,y,Y,1.09,1.13,'brass')
        self.part('Street shop • rolled shutter')
        b(.50,.575,.045,.165,.15,2.55,'frame');b(3.895,3.97,.045,.165,.15,2.55,'frame')
        b(.575,3.895,.078,.151,2.195,2.55,'bottle')
        if self.close:
            for n in range(6):
                h=2.201+n*.057
                b(.575,3.895,.054,.078,h,h+.022,'frame')
            for x in [.654,3.765]:b(x,x+.05,.055,.078,2.232,2.251,'brass')
        if self.visual:b(.55,3.92,.20,.58,2.55,2.83,'frame')
        self.part('Bench')
        b(.91,3.045,.31,.91,.887,.975,'top')
        if not self.medium:
            b(1.01,1.15,.337,.883,.15,.887,'bench')
            b(2.83,2.97,.337,.883,.15,.887,'bench')
        else:
            for i,x in enumerate([1.01,2.83]):
                for y in [.347,.753]:
                    b(x,x+.140,y,y+.119,.15,.887,'bench')
                b(x,x+.14,.466,.753,.209,.294,'drawer')
                if self.close:
                    self.local('S')
                    if i==0:pt=[(1.15,.600),(1.15,.707),(1.330,.887),(1.437,.887)]
                    else:pt=[(2.83,.600),(2.83,.707),(2.65,.887),(2.543,.887)]
                    self.panel(pt,.37,.45,'bench')
            b(1.15,2.83,.38,.448,.303,.388,'top')
            b(1.15,2.83,.79,.858,.303,.388,'top')
            b(1.15,2.83,.47,.505,.795,.887,'drawer')
    def stair(self):
        b=self.box
        self.part('Independent stair')
        b(4.16,4.34,.2,B,.15,3.15,'brick')
        for j in range(17):
            h=.15+(j+1)*CLIMB
            b(4.34,5.8,A+j*T,A+(j+1)*T,.15,h,'tile')
            if self.close:
                b(4.34,5.8,A+j*T-.015,A+j*T,h-.028,h,'hand')
        b(4.34,5.8,B,B+.18,.15,3.15,'brick')
        if self.close:
            # Continuous handrail; three wall seats on each side.
            for x in [4.42,5.72]:
                self.m.beam(np.array([x,A,.15+CLIMB+.90])-ORIGIN,np.array([x,B,3.35+.90])-ORIGIN,.055,.058,'hand')
                for j in [1,8,13]:
                    h=.15+(j+1)*CLIMB+.9
                    b(*( (4.34,4.3925) if x<5 else (5.7475,5.8)),A+j*T-.02,A+j*T+.02,h-.015,h+.015,'iron')
    def balcony(self):
        b=self.box
        self.part('Street balcony')
        b(.04,5.96,-.95,-.048,3.15,3.35,'cream')
        if self.visual:
            self.local('E')
            for x in [.34,3.04,5.68]:
                end=-.04 if (self.medium and x!=3.04) else 0
                # Three individually profiled stepped corbels: two convex extrusions.
                self.panel([(-.86,3.15),(end,3.15),(end,3.005),(-.55,3.005),(-.86,3.088)],6-x-.11,6-x+.11,'cream')
                self.panel([(-.55,3.005),(end,3.005),(end,2.81),(-.216,2.81)],6-x-.096,6-x+.096,'sill')
        if not self.visual:
            b(.12,5.88,-.887,-.841,3.35,4.35,'bottle')
            for x in [.12,5.834]:b(x,x+.046,-.841,-.04,3.35,4.35,'bottle')
            return
        tip=-.04 if self.medium else 0
        for low in [3.375,4.292]:
            b(.119,5.881,-.903,-.832,low,low+.058,'bottle')
            for x in [.119,5.81]:b(x,x+.071,-.832,tip,low,low+.058,'bottle')
        for x in [.129,5.819,1.55,2.97,4.405]:
            b(x,x+.052,-.89,-.84,3.35,3.375,'bottle')
        count=40 if self.close else 24 if self.medium else 12
        for x in np.linspace(.155,5.845,count+1):
            w=.025 if self.close else .036 if self.medium else .069
            b(x-w/2,x+w/2,-.883,-.851,3.433,4.292,'bottle')
        for x in [.155,5.845]:
            for y in np.linspace(-.718,-.11,6 if self.close else 4 if self.medium else 2):
                b(x-.017,x+.017,y-.019,y+.019,3.433,4.292,'bottle')
    def storey(self):
        b=self.box
        self.part('Upper floor')
        self.band(3.15,3.35,.048,'cream')
        # Three strips surround a courtyard and the stair opening.
        b(.20,5.8,.20,A,3.15,3.35,'floor')
        b(.20,4.34,A,4.95,3.15,3.35,'floor')
        b(.20,2,4.95,6.95,3.15,3.35,'floor')
        b(4,4.34,4.95,B,3.15,3.35,'floor')
        b(4,5.8,B,6.95,3.15,3.35,'floor')
        b(.2,5.8,6.95,9.8,3.15,3.35,'floor')
        self.outer(True)
        self.part('Stair guard')
        b(4.2,5.8,A-.12,A,3.35,4.37,'parapet')
        b(4.20,4.34,A,B,3.35,4.37,'parapet')
        if self.visual:
            b(4.2,5.8,A-.12,A,4.37,4.424,'hand')
            b(4.2,4.34,A,B,4.37,4.424,'hand')
        self.part('Lightwell guard')
        for z,Z,m in [(3.35,4.33,'brick'),(4.33,4.412,'cream')]:
            b(1.85,4.15,4.80,4.95,z,Z,m)
            b(1.85,4.15,6.95,7.10,z,Z,m)
            b(1.85,2,4.95,6.95,z,Z,m)
            b(4,4.15,4.95,6.95,z,Z,m)
        # Full-height corner posts support the edge beams around the open well.
        for x in [1.85,4]:
            for y in [4.80,6.95]:b(x,x+.15,y,y+.15,4.412,6.28,'brick')
        self.balcony()
    def fall(self,x,X,y,Y,z,func,k):
        # Plane from the chosen pitch function, solid edge and level underside at z.
        pts=[(x-3,y-5),(X-3,y-5),(X-3,Y-5),(x-3,Y-5)]
        s=[(a,b,z) for a,b in pts];t=[(a,b,func(a+3,b+5)) for a,b in pts]
        self.m.face(s[::-1],k); self.m.face(t,k)
        for i,j in [(0,1),(1,2),(2,3),(3,0)]:
            self.m.face([s[i],s[j],t[j],t[i]],k)
    def ground(self):
        b=self.box
        self.part('Shop • stone plinth')
        b(-.056,6.056,-.056,4.95,0,.15,'sill')
        b(-.056,2,4.95,6.95,0,.15,'sill')
        b(4,6.056,4.95,6.95,0,.15,'sill')
        b(-.056,6.056,6.95,10.056,0,.15,'sill')
        if self.medium:
            self.fall(2,3.925,4.95,6.95,0,lambda x,y:.15-.0175*(x-2),'court')
            b(3.925,4,4.95,6.95,0,.084,'inside')
            if self.close:
                for t in np.linspace(4.96,6.91,32):
                    b(3.925,4,t,t+.028,.084,.116,'iron')
            else:b(3.925,4,4.95,6.95,.084,.116,'iron')
        else:b(2,4,4.95,6.95,0,.124,'court')
        self.part('Shop • well piers')
        for x in [1.85,4]:
            for y in [4.80,6.95]:b(x,x+.15,y,y+.15,.15,3.15,'brick')
        self.outer(False)
        self.stair();self.entrance()
    def terrace(self):
        b=self.box
        self.part('Roof')
        if self.medium:
            for lo,hi,t,k in [(6.28,6.351,.044,'sill'),(6.351,6.40,.092,'cream'),
                              (6.40,6.50,.145,'cap'),(6.5,6.59,.165,'cream')]:
                self.band(lo,hi,t,k,.16)
        else:
            self.band(6.28,6.351,.044,'sill',.16)
            self.band(6.351,6.59,.165,'cream',.16)
        # Rain runs to the right, then rearwards, exiting the parapet at the
        # valley's low point. Carve the scupper through the edge bands below.
        for x,X,y,Y in [(.16,5.84,.16,4.8),(.16,1.70,4.8,7.1),(4.30,5.84,4.8,7.1),
                        (.16,5.84,7.1,9.66),(.16,5.84,9.66,9.84)]:
            self.fall(x,X,y,Y,6.28,bottom,'roof')
        self.part('Terrace parapet')
        self.band(6.59,7.287,0,'parapet',.16)
        self.band(7.287,7.36,.052,'cap',.18)
        if self.visual:
            for x in [-.016,5.50]:
                for y in [-.048,9.82]:
                    b(x,x+.516,y,y+.228,7.36,7.40,'cap')
            for x in [0,5.524]:
                for y in [-.053,10]:
                    b(x,x+.476,y,y+.053,6.59,7.287,'sill')
            for x in [-.046,6.]:
                for y in [0,9.55]:
                    b(x,x+.046,y,y+.45,6.59,7.287,'sill')
        # Bonded, inward-draining light scoop. The through-opening is 2 m per axis
        # at the ceiling and widens out to 2.30 by 2.0 m at the exposed lip.
        for y,Y in [(4.8,4.95),(6.95,7.10)]:
            b(1.70,4.30,y,Y,6.28,6.76,'cap')
        for sign in (-1,1):
            profile=[(1.,6.28),(1.30,6.28),(1.30,6.76),(1.15,6.76)]
            self.local('S')
            self.panel([(3+sign*x,z) for x,z in profile],4.95,6.95,'cap')
    def water(self):
        b=self.box
        self.part('Rainwater stack')
        if not self.visual:
            b(5.84,6.165,9.59,9.73,6.351,6.45,'cap')
            return
        # An inset scupper flows into a recessed bead and a hollow vertical throat.
        if self.close:
            ring=[(6.061,9.609),(6.153,9.609),(6.153,9.711),(6.061,9.711)]
            inside=[(6.071,9.619),(6.143,9.619),(6.143,9.701),(6.071,9.701)]
            for i in range(4):
                j=(i+1)%4
                a,c=[np.array([ring[k][0]-3,ring[k][1]-5,.12]) for k in (i,j)]
                u,v=[np.array([inside[k][0]-3,inside[k][1]-5,.12]) for k in (i,j)]
                d=np.array([0,0,6.33])
                self.m.face([a,c,c+d,a+d],'frame')
                self.m.face([v,u,u+d,v+d],'black')
                self.m.face([a,u,v,c],'iron')
                self.m.face([a+d,c+d,v+d,u+d],'iron')
            for h in [.62,2.26,3.95,5.36,6.135]:
                b(6,6.061,9.64,9.68,h,h+.044,'frame')
                b(6.05,6.161,9.59,9.609,h,h+.044,'bottle')
                b(6.05,6.161,9.711,9.73,h,h+.044,'bottle')
                b(6.153,6.161,9.609,9.711,h,h+.044,'bottle')
        else:
            b(6.061,6.153,9.609,9.711,.12,6.45,'frame')
        b(5.84,6.061,9.59,9.73,6.351,6.45,'cap')
        b(6.153,6.174,9.59,9.73,6.351,6.59,'bottle')
        for y,Y in [(9.59,9.609),(9.711,9.73)]:
            b(6.061,6.153,y,Y,6.351,6.45,'bottle')
            b(6.061,6.153,y,Y,6.45,6.59,'bottle')
    def make(self):
        self.ground()
        self.storey()
        self.terrace(); self.water()
        bad=[]
        a=np.array([j for k,j in self.rectangles])
        for i,(k,v) in enumerate(self.rectangles):
            widths=np.minimum(a[:i,1::2],v[1::2])-np.maximum(a[:i,0::2],v[0::2])
            for j in np.where(np.all(widths>1e-6,axis=1))[0]:
                bad.append((k,v.tolist(),self.rectangles[j][0],a[j].tolist()))
        assert not bad,bad[:10]
        compact(self.m,{g['name'] for g in self.moving})
        name=['LOD0','LOD1','LOD2','collision'][self.lod]
        self.m.write(name)
        return self

def cameras(ground):
    s=dict(units='metres. X right, Y toward rear, Z up. glTF x,z,-y. Origin at grade below wall centre.',
        longestFootprint=11.115,
        illumination=dict(sky=[.42,.44,.50],lights=[
            dict(directionToLight=[-5,-4,8],angle=15,energy=1.65,color=[1,.92,.83]),
            dict(directionToLight=[5,2,4],angle=27,energy=1.31,color=[.91,.96,1]),
            dict(directionToLight=[1,-10,1],angle=42,energy=1.06,color=[1,.95,.87])]),
        orthographic={n:dict(target=t,eye=e,span=12,size=[864,864]) for n,t,e in [
           ('front',[.1,0,3.70],[.1,-22,3.70]),
           ('right',[0,-.39,3.70],[22,-.39,3.70]),('top',[.1,-.39,0],[.1,-.39,22])]},
        orbit=dict(target=[.09,-.38,3.63],span=14.9,size=[432,360],frames=48,elevation=19),
        impostor=dict(target=[.09,-.38,3.63],span=14.9,size=[240,240],frames=16,elevation=13,highElevation=55),
        leafPivots=ground.moving)
    (BASE/'cameras.json').write_text(json.dumps(s,indent=2,ensure_ascii=False)+'\n')
if __name__=='__main__':
    homes=[House(i).make() for i in range(4)];cameras(homes[0])
