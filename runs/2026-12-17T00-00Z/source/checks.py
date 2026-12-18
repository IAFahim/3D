"""Intersect exact exported face triangles. Exclude opposing solid contacts and zero-area edge touches."""
import hashlib, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from mesh import BASE
import struct

def orient(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
def intersection_area(a,b):
    # Convex Sutherland–Hodgman clipping is exact for triangles apart from floating-point error.
    p=list(a)
    if orient(*b)<0:b=b[::-1]
    for u,v in zip(b,np.roll(b,-1,axis=0)):
        if not p:return 0.
        q=[];old=p[-1];before=orient(u,v,old)
        for new in p:
            after=orient(u,v,new)
            if (before>=-1e-14)!=(after>=-1e-14):
                q.append(old+(new-old)*before/(before-after))
            if after>=-1e-14:q.append(new)
            old,before=new,after
        p=q
    return abs(.5*sum(orient(p[0],a,b) for a,b in zip(p[1:],p[2:]))) if len(p)>2 else 0.

def scan(a):
    cross=np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0])
    normal=cross/np.linalg.norm(cross,axis=1)[:,None]
    offset=np.einsum('ij,ij->i',normal,a[:,0])
    packs=defaultdict(list)
    keys=np.round(np.column_stack([normal,offset]),5)
    for j,k in enumerate(keys):packs[tuple(k)].append(j)
    grouped=[]
    for k,ids in packs.items():
        if len(ids)<2: continue
        ax=int(np.argmax(np.abs(k[:3])))
        p=np.delete(a[ids],ax,axis=2);low=p.min(1);high=p.max(1)
        ids=np.array(ids); n=normal[ids]; d=offset[ids]
        order=np.argsort(low[:,0],kind='stable')
        for wi,i in enumerate(order):
            j=order[wi+1:np.searchsorted(low[order,0],high[i,0]-1e-9,side='left')]
            j=j[(high[j,1]>low[i,1]+1e-9)&(low[j,1]<high[i,1]-1e-9)]
            for k in j:
                # Verify the actual exact-GLB plane, not just the candidate hash bucket.
                if np.dot(n[i],n[k])<1-1e-12 or max(abs(a[ids[k]]@n[i]-d[i]))>2e-7:continue
                area=intersection_area(p[i],p[k])/abs(n[i,ax])
                if area>1e-9: grouped.append([int(ids[i]),int(ids[k]),area])
    return grouped


def load(name):
    file=BASE/'model'/(name+'.glb')
    data=file.read_bytes()
    size=struct.unpack_from('<I',data,12)[0]
    d=json.loads(data[20:20+size])
    raw=data[28+size:]
    def v(idx):
        a=d['bufferViews'][idx]
        return raw[a['byteOffset']:a['byteOffset']+a['byteLength']]
    pts=np.frombuffer(v(0),'<f4').reshape(-1,3).astype(float)
    pts=pts[:,[0,2,1]]*[1,-1,1]+[3,5,0]
    idx=np.frombuffer(v(2 if name=='collision' else 4),'<u2').reshape(-1,3)
    groups=d['meshes'][0]['extras']['startIndexByComponent']
    ids={label:start//3 for label,start in groups}
    labels=np.array([g for (g,start),(_,end) in zip(groups,groups[1:]+[['end',len(idx)*3]]) for _ in range((end-start)//3)])
    return pts[idx],labels,hashlib.sha256(data).hexdigest()

def axis_hits(tri,origin,axis):
    select=[i for i in range(3) if i!=axis]
    points=tri[:,:,select];spot=np.array(origin)[select]
    use=np.all((points.min(1)<spot+1.e-7)&(points.max(1)>spot-1.e-7),1)
    a,b,c=points[use].transpose(1,0,2)
    u,v=b-a,c-a;r=spot-a
    cross=lambda x,y: x[:,0]*y[:,1]-x[:,1]*y[:,0]
    det=cross(u,v); div=np.where(det!=0,det,1.)
    q=cross(r,v)/div;w=cross(u,r)/div
    ok=(abs(det)>1.e-11)&(q>=-1.e-7)&(w>=-1.e-7)&(q+w<=1.0000001)
    return np.unique(np.round(np.einsum('ij,ij->i',tri[use,:,axis],np.column_stack([1-q-w,q,w]))[ok],6))

def overlaps():
    report={}
    for name in ['LOD0','LOD1','LOD2','collision']:
        tri,labels,sha=load(name)
        dup=scan(tri)
        print(name,'triangles',len(tri),'overlaps',len(dup))
        kinds={}
        for i,j,area in dup:
            key=str((labels[i],labels[j]))
            if key in kinds:continue
            print((i,j,area),key,np.round(tri[[i,j]],5))
            kinds[key]=1
        report[name]=dict(sha256=sha,triangles=len(tri),coincidentFacePairs=len(dup))
    return report
def motion(tri,labels,leaves):
    """Extremise projected leaf corners across the entire quarter turn, not just selected frames."""
    floor=1e9
    report=[]
    q=tri.copy()
    for item in leaves:
        name=item['name'];sign=np.sign(item['angleDegrees'])
        grp=labels==name
        if not np.any(grp):continue
        p=np.array(item['axis'])+[3,5,0]
        axis='S' if name=='Stair door' else name.split(' ')[1][0]
        forward=np.array({'S':[1.,0.],'N':[-1.,0.],'W':[0.,-1.],'E':[0.,1.]}[axis])*sign
        inward=np.array({'S':[0.,1.],'N':[0.,-1.],'W':[1.,0.],'E':[-1.,0.]}[axis])
        atom=tri[grp].reshape(-1,3)
        ux=(atom[:,:2]-p[:2])@forward;uy=(atom[:,:2]-p[:2])@inward
        # u(t)=u cos(t)-v sin(t). Include the angular extremum when it lies inside.
        radii=np.hypot(ux,uy)
        lo=np.minimum(ux,-uy);hi=np.maximum(ux,-uy)
        lo=np.where((ux<0)&(uy>0),-radii,lo)
        hi=np.where((ux>0)&(uy<0),radii,hi)
        # Once u(t) < 0 the point is beyond the hinge line and its inward
        # coordinate decreases to u(0) at 90°. Any triangle wholly more
        # than the jamb depth from the pivot is then already behind the wall.
        depth=.20-(.138 if name=='Stair door' else .130)
        near=np.repeat(ux.reshape(-1,3).min(1)<=depth+1e-7,3)
        low=float(lo[near].min()-ux.min()+.005)
        high=float(ux.max()+.005-hi.max())
        assert min(low,high)>.00001,(name,low,high)
        floor=min(floor,low,high)
        # The sweep projects only inward for the opening angle. None of the leaves
        # projects further into the room than the unobstructed bay behind each jamb.
        reach=np.maximum(ux,uy)
        reach=np.where((ux>0)&(uy>0),radii,reach)
        result=dict(name=name,jambClearanceM=round(low,7),strikeOrHalfMeetingClearanceM=round(high,7),
                    maximumRadiusM=round(float(reach.max()),6))
        report.append(result)
        u=p[:2]+np.outer(-uy,forward)+np.outer(ux,inward)
        opened=atom.copy()
        opened[:,:2]=u
        q[grp]=opened.reshape(-1,3,3)
    return q,report

def inspect(name,leaves):
    tri,labels,sha=load(name)
    opened,leaf=motion(tri,labels,leaves)
    assert len(leaf)==(25 if name=='LOD0' else 1)
    # 810-mm full-height corridor at the right of the bench and 830-mm at the stair.
    for x in np.linspace(3.061,3.871,11):
        for y in np.linspace(.02,1.55,9):
            hits=axis_hits(tri,[x,y,0],2)
            assert np.any(abs(hits-.15)<1e-5) and not np.any((hits>.15001)&(hits<2.16)),(x,y,hits)
    for x in np.linspace(4.46,5.29,10):
        for z in [.32,.52,1.,1.12,1.75,2.17]:
            before=axis_hits(tri,[x,0,z],1)
            after=axis_hits(opened,[x,0,z],1)
            assert np.any((before>0)&(before<.22)) and not np.any((after>0)&(after<1.38)),(x,z,before,after)
    for x in np.linspace(4.49,5.65,8):
        for i in range(19):
            y=1.44+.27*(i-.5)
            h=.15+i*(3.2/18)
            heights=axis_hits(opened,[x,y,0],2)
            assert np.any(abs(heights-h)<1e-5) and not np.any((heights>h+.00001)&(heights<h+2.1)),(x,y,h,heights)
    # The protected court route connects the stair landing to both balcony doors.
    paths=[(5.04,6.23),(5.04,8.06),(.98,8.06),(.98,1.06),(3.58,1.06)]
    for a,b in zip(paths,paths[1:]):
        for x,y in np.linspace(a,b,15):
            for dx,dy in [(0,0),(.39,0),(-.39,0),(0,.39),(0,-.39)]:
                # Clip the first backwards sample to the landing proper.
                if y+dy<6.05 and x>4.8:continue
                p=[x+dx,y+dy,0]
                hits=axis_hits(tri,p,2)
                assert np.any(abs(hits-3.35)<1e-6) and not np.any((hits>3.35001)&(hits<5.46)),(p,hits)
    court=[]
    for x in [2.1,3.,3.9]:
        for y in [5.12,5.93,6.80]:
            hits=axis_hits(tri,[x,y,0],2)
            assert not np.any(hits>.16),hits
            court.append(hits[-1])
    if name=='LOD0':
        for center in [1.65,4.4]:
            for x in np.linspace(center-.55,center+.55,9):
                hits=axis_hits(opened,[x,0,4.28],1)
                assert not np.any((hits>-.79)&(hits<1.26)),(x,hits)
        for x in [6.08,6.10,6.134]:
            for y in [9.63,9.66,9.69]:
                hits=axis_hits(tri,[x,y,0],2)
                assert not np.any((hits>.10)&(hits<6.48)),hits
    return dict(sha256=sha,stairRisers=18,nominalRise=3.2/18,treads=17,treadDepth=.27,
                testedWidthStair=1.16,testedHeadroomStair=2.10,testedDoorWidth=.83,
                testedShopPassage=.81,upperRouteCentreline=paths,upperHeadroomVerified=2.10,
                lightwellRayFloorZM=court,movingLeaves=leaf)
if __name__=='__main__':
    assert __debug__
    checks=overlaps()
    for record in checks.values():assert record['coincidentFacePairs']==0
    leaves=json.loads((BASE/'cameras.json').read_text())['leafPivots']
    for n in ['LOD0','collision']:
        checks[n].update(inspect(n,leaves))
    (BASE/'benchmark'/'physical-checks.json').write_text(json.dumps(checks,indent=2)+'\n')
