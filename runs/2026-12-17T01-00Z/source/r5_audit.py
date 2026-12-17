"""Exact Round 5 wall fixtures, eave shell and rendered reference residuals."""
import json,math
import numpy as np
from PIL import Image
from audit import shape,axis_hits,BASE
from r4_audit import read,palette
from r4_plates import mask,side,roof

def eave():
    _,_,g,_,r=shape('LOD2')
    t=g['Open front eave gutter and two outward spill spouts']
    roof=g['Four-way corrugated hipped roof']
    edges={}
    for tri in t:
        v=[tuple(np.round(row.astype(float),6)) for row in tri]
        for a,b in zip(v,v[1:]+v[:1]):
            e=tuple(sorted((a,b)))
            edges[e]=edges.get(e,0)+1
    assert len(t)==20 and set(edges.values())=={2},(len(t),set(edges.values()))
    shared=[]
    for x in np.linspace(-4.78,4.78,13):
        for z in (4.080,4.087,4.094):
            a=axis_hits(roof,[x,0,z],1);b=axis_hits(t,[x,0,z],1)
            assert len(a)>=2 and len(b)==2,(x,z,a,b)
            lap=min(a.max(),b.max())-max(a.min(),b.min())
            assert lap>=.0145,(x,z,lap)
            shared.append(float(lap))
    n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
    assert (n[:,1]<-1e-4).sum()==4 and (n[:,2]<-1e-4).sum()>=4
    return dict(sha256=r['sha256'],triangles=len(t),boundaryEdges=0,seatSamples=len(shared),minimumSeatM=min(shared),returnDepthM=.14,outwardBottomTriangles=int((n[:,1]<-1e-4).sum()))

def hardware():
    d,a,sha=read('interactive')
    _,_,g,_,_=shape('LOD0')
    doors=json.loads((BASE/'cameras.json').read_text())['doors'][2:]
    reports=[]
    for item in doors:
        name=item['name'];p=np.array(item['pivot'])
        s=np.sign(p[0]);hs=1 if ' 1 ' in name else -1
        lo,hi=(-1.316,-.424) if hs==1 else (1.054,1.946)
        h=-p[2];latch=hi if hs==1 else lo
        inode=next(i for i,v in enumerate(d['nodes']) if v['name']==name+' hinge')
        hn=d['nodes'][inode];leaf=d['nodes'][hn['children'][0]]
        assert np.allclose(hn['translation'],p) and np.allclose(leaf['translation'],-p)
        ch=next(v for v in d['animations'][0]['channels'] if v['target']['node']==inode)
        sam=d['animations'][0]['samplers'][ch['sampler']]
        q=a(sam['output']);times=a(sam['input']).ravel()
        assert np.array_equal(times,(0.,1.,2.)) and np.array_equal(q[[0,2]],[[0,0,0,1],[0,0,0,1]])
        assert abs(2*math.atan2(q[1,1],q[1,3])-math.radians(item['degreesOpenY']))<1e-5
        prim=d['meshes'][leaf['mesh']]['primitives'][0]
        ix=a(prim['indices']).reshape(-1,3);t=a(prim['attributes']['POSITION'])[ix]
        assert np.array_equal(t,g[name])
        faces={k:t[palette(prim,a,k,ix)] for k in ('panel','hinge','dark')}
        stat=d['meshes'][0]['primitives'][0];stat_ix=a(stat['indices']).reshape(-1,3)
        fixed=a(stat['attributes']['POSITION'])[stat_ix]
        dep=g[name.replace(' leaf',' fixed jamb hardware')]
        fp=fixed[((s*fixed[:,:,0]>=1.019)&(s*fixed[:,:,0]<=1.038)&(abs(fixed[:,:,2]+h)<.041)).all(1)]
        assert len(fp)>=100,(name,len(fp))
        report=[]
        sight=[0,1.436,-(latch-hs*.049)]
        mp=axis_hits(faces['panel'],sight,0)
        assert len(mp)==2
        def group(key,x0,x1):
            x=t[:,:,0]*s
            return t[palette(prim,a,key,ix)&(x>=x0-1.e-6).all(1)&(x<=x1+1.e-6).all(1)]
        for tag,ranges in [('hall',((.969,.983),(.943,.974))),('room',((1.019,1.033),(1.028,1.059)))]:
            mount=axis_hits(group('hinge',*ranges[0]),sight,0)
            grip=axis_hits(group('dark',*ranges[1]),sight,0)
            lap=lambda a,b:min(a[-1],b[-1])-max(a[0],b[0])
            assert len(mount)==len(grip)==2 and lap(mp,mount)>.0038 and lap(mount,grip)>.0048,(name,tag,mp,mount,grip)
            report.append(dict(side=tag,mountIntoWoodM=float(lap(mp,mount)),gripIntoMountM=float(lap(mount,grip))))
        seats=[]
        for z in (.818,2.134):
            def ray(q,dz):return [s*1.030,z+dz,0]
            f=axis_hits(dep,ray(0,.011),2)
            j=axis_hits(g[('West' if s<0 else 'East')+' hall partition'],ray(0,.011),2)
            expect=-h+hs*.040
            assert any(abs(f-expect)<1.e-6),(name,z,f,j)
            expectedTrim=-(lo if hs==1 else hi)
            assert np.any(abs(j-expectedTrim)<1.e-6) and hs*(expect-expectedTrim)>.027,(name,z,f,j)
            moving=axis_hits(faces['hinge'],[0,z+.033,-(h+hs*.026)],0)
            plank=axis_hits(faces['panel'],[0,z+.033,-(h+hs*.026)],0)
            assert len(moving)==len(plank)==2
            fit=min(moving[-1],plank[-1])-max(moving[0],plank[0])
            assert fit>.0029
            seats.append(dict(heightM=z,fixedStrapPastJambM=float(hs*(expect-expectedTrim)),movingStrapIntoLeafM=float(fit)))
        reports.append(dict(leaf=name,staticHingeEvidenceTriangles=len(fp),motionDeg=item['degreesOpenY'],gripSeats=report,twoHingeSeats=seats))
    return dict(interactiveSHA256=sha,doors=reports)

def comparison():
    r4=json.loads((BASE/'benchmark'/'r4-baseline.json').read_text())
    rows={}
    for name,box in [('front',(320,286,525,356)),('right',(322,306,525,355)),('top',(274,229,568,308))]:
        data={}
        for kind in ('reference','render'):
            im=Image.open(BASE/kind/(name+'.png')).convert('RGBA');rgb=np.asarray(im.crop(box))[:,:,:3].astype(float)
            y=rgb@np.array([.2126,.7152,.0722])
            il=np.abs(np.diff(y,axis=1))
            curve=y.mean(axis=0)
            curve=curve-np.convolve(np.pad(curve,(10,10),mode='edge'),np.ones(21)/21.,mode='valid')
            acf=[float(np.corrcoef(curve[:-j],curve[j:])[0,1]) for j in range(4,17)]
            p=round(float(np.argmax(acf)+4),3)
            data[kind]=dict(adjacentMeanAbsLuma=float(il.mean()),xyzStd=rgb.std((0,1)).round(3).tolist(),peakLagPx=p,acf4to16=acf)
            if name=='right':data[kind]['shape']=side(im)
            elif name=='top':data[kind]['shape']=roof(im)
            else:
                yy,xx=np.nonzero(mask(im))
                data[kind]['shape']=dict(apex=int(yy.min()),stepBottom=int(yy.max()),bounds=[int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())])
        rows[name]=dict(box=box,Round4=r4[name],Round5=data)
    return rows
if __name__=='__main__':
    o=dict(lod2Fascia=eave(),interiorDoorHingesAndGrips=hardware(),registeredRibAndSilhouettes=comparison())
    (BASE/'benchmark'/'round-5-exact.json').write_text(json.dumps(o,indent=2)+'\n')
    print('R5 exact checks: 4 rooms, mounted LOD2 fascia, 3 registered reference diagnostics.')

