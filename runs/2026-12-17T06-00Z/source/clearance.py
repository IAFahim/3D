"""Check exact serialized mesh, movement and collision targets. Not a building-code test."""
from pathlib import Path
import numpy as np, json, os, struct, math, hashlib
from PIL import Image
from audit import BASE,shape,scan,axis_hits
def measure(name):
    all_t,n,g,lab,summary=shape(name)
    assert not scan(all_t,n)
    def toxyz(t):
        return t[...,[0,2,1]]*[1,-1,1]
    parts={name:toxyz(t) for name,t in g.items()}
    names=['West entry','East entry']
    fixed=np.concatenate([v for k,v in parts.items() if k not in names])
    # Open prism is completely empty except the two leaves, floor and head (mounts).
    lo=fixed.min(1);hi=fixed.max(1)
    stops=parts['Exterior rebated door stops']
    allowed=np.concatenate([v for k,v in parts.items() if k not in names and k!='Exterior rebated door stops'])
    a=np.array([-.52,-1.45,.525])+1e-6
    b=np.array([.52,-.51,2.62])-1e-6
    assert not np.any(np.all((allowed.min(1)<b)&(allowed.max(1)>a),axis=1))
    for side in [-1,1]:
        for xi in [.494,.500,.511,.519]:
            for zz in [.535,1.5,2.61]:
                wh=axis_hits(stops,[side*xi,0,zz],1)
                assert len(wh)==2 and wh[1]-wh[0]>.043
    # Just beyond the jamb the room opens to full width; check it explicitly
    # so the inner pull may sweep toward the wall once inside, never through it.
    c=np.array([-.65,-1.03,.525])+1e-6
    d=np.array([.65,-.51,2.62])-1e-6
    assert not np.any(np.all((lo<d)&(hi>c),axis=1))
    settings=json.loads((BASE/'cameras.json').read_text())
    opened=[]
    details={}
    for item in settings['doors']:
        triangles=parts[item['name']]
        vertices,index=np.unique(triangles.reshape(-1,3),axis=0,return_inverse=True)
        index=index.reshape(-1,3)
        x,z,w=item['pivot']
        theta=np.radians(np.linspace(0,item['degreesOpenY'],361))
        u,v=vertices[:,0]-x,vertices[:,1]+w
        xx=x+np.cos(theta[:,None])*u-np.sin(theta[:,None])*v
        yy=-w+np.sin(theta[:,None])*u+np.cos(theta[:,None])*v
        rmax=np.sqrt(u*u+v*v).max()
        # Maximum displacement from a sampled position up to 0.125 degrees away.
        allowance=rmax*np.radians(.125)
        guide=xx*np.sign(x)
        gx,gy=guide[:,index],yy[:,index]
        ycrit=-1.03+allowance
        keep=gy<=ycrit
        gaps=[np.where(keep,gx,-np.inf).max()]
        for k in range(3):
            j=(k+1)%3
            a,c=gy[:,:,k],gy[:,:,j]
            crossed=keep[:,:,k]!=keep[:,:,j]
            x1,x2=gx[:,:,k],gx[:,:,j]
            if crossed.any():
                f=(ycrit-a[crossed])/(c[crossed]-a[crossed])
                gaps.append(np.max(x1[crossed]+f*(x2[crossed]-x1[crossed])))
        limit=max(gaps)
        assert guide.min()>allowance and guide.max()+allowance<.65
        assert limit+allowance<.52,(name,limit,allowance)
        # Independent AABB separation bound against the fixed stop. The
        # stop and leaf overlap in Z by design, so XY alone must separate them.
        xhi=guide[:,index].max(2);xlo=guide[:,index].min(2)
        yhi=yy[:,index].max(2);ylo=yy[:,index].min(2)
        stop=np.concatenate([v for v in stops if (v[:,0]*np.sign(x)>.48).all()]).reshape(-1,3)
        xm=(stop[:,0]*np.sign(x)).min();xM=(stop[:,0]*np.sign(x)).max()
        ym,yM=stop[:,1].min(),stop[:,1].max()
        clearance=np.maximum.reduce([xm-xhi,xlo-xM,ym-yhi,ylo-yM]).min()-allowance
        assert clearance>0,(name,clearance)

        assert yy.min()-allowance>-1.45 and yy.max()+allowance<-.51
        assert vertices[:,2].min()>=.525-1e-6 and vertices[:,2].max()<=2.62+1e-6
        seat=np.isclose(vertices[:,2],.525)|np.isclose(vertices[:,2],2.62)
        assert not seat.any() or np.allclose(np.hypot(u[seat],v[seat]),.011,rtol=1e-4)
        if name=='LOD0':assert seat.sum()==24
        details[item['name']]=dict(degrees=[0,item['degreesOpenY']],sampleCount=len(theta),
            radius=float(rmax),continuousBound=float(allowance),minimumCenterClearanceBound=float(guide.min()-allowance),
            minimumJambClearanceBound=float(.52-limit-allowance),minimumStopClearanceBound=float(clearance),openHalfClearance=float(guide[-1].min()),
            hingeSeats=int(seat.sum()),sweepExtentY=[float(yy.min()-allowance),float(yy.max()+allowance)])
        p=triangles.copy()
        ang=theta[-1];c,s=np.cos(ang),np.sin(ang)
        p[:,:,0]=x+c*(triangles[:,:,0]-x)-s*(triangles[:,:,1]+w)
        p[:,:,1]=-w+s*(triangles[:,:,0]-x)+c*(triangles[:,:,1]+w)
        opened.append(p)
    full=np.concatenate([fixed]+opened)
    clear=sum(row['openHalfClearance'] for row in details.values())
    assert clear>.75
    # Continuous horizontal clearance: any triangle AABB crossing these regions is a failure.
    def free(a,b):
        ll,hh=full.min(1),full.max(1)
        assert not np.any(np.all((ll<np.array(b)-1e-6)&(hh>np.array(a)+1e-6),axis=1)),name
    for off in [-.04,0,.04]:
        free([off-.37,-3.4,.525],[off+.37,1.94,2.59])
    free([-3.55,.02,.525],[3.55,1.94,2.59])
    rise=[]
    for i in range(3):
        for x in np.linspace(-.55,.55,5):
            for y in np.linspace(-3.39+i*.3,-3.13+i*.3,5):
                d=axis_hits(full,[x,y],2)
                assert np.isclose(d[d<2].max(),(i+1)*.175),(i,x,y,d)
        rise.append((i+1)*.175)
    for x in [-.3533,0.,.3472]:
        for y in [-2.42,-1.885,-1.291,-1.093,-.637,.31,1.888]:
            d=axis_hits(full,[x,y],2)
            assert np.isclose(d[d<2].max(),.525)
            assert d[d>2.].min()>=2.61
    beams=parts['Porch cheek beams and infill']
    for sign,wall in [(-1,'West earthen masonry'),(1,'East earthen masonry')]:
        for x in [3.72,3.83,3.94]:
            for z in [2.82,2.88,2.95]:
                origin=[sign*x,0,z]
                cheek=axis_hits(beams,origin,1)
                assert np.allclose(cheek,[-2.30,-1.27],atol=1e-6)
                timber=axis_hits(parts['Veranda beam and cut rafters'],origin,1)
                earth=axis_hits(parts[wall],origin,1)
                assert np.isclose(timber,-2.30).any() and np.isclose(earth,-1.27).any()
    roof=parts['Corrugated tin pitches']
    facing=np.cross(roof[:,1]-roof[:,0],roof[:,2]-roof[:,0])
    top=facing[:,2]>.00001
    # Sign of surface drainage must be outward, free of flat or inward pitched cells.
    assert np.all(roof[top].mean(1)[:,1]*facing[top,1]>0)
    if name=='LOD0':
        for y in [-2.68,-2.,-.32,-.03,.03,.32,2.,2.68]:
            for x in np.linspace(-4.265,4.265,135):
                d=axis_hits(np.concatenate([roof,parts['Folded ridge and barge trim']]),[x,y],2)
                assert len(d)>=2 and d.max()>4.17-.4565*abs(y)
        # Undirected edge incidence two, opposite winding, positive volume on both
        # exact exported pitches. This includes every rib's uphill cap under
        # the ridge and both sheet ends; snapped to one micron.
        evidence={}
        for sign in [-1,1]:
            ply=roof[roof[:,:,1].mean(1)*sign>0]
            unique,ii=np.unique(np.round(ply.reshape(-1,3),6),axis=0,return_inverse=True)
            ab=ii.reshape(-1,3)
            xy=np.concatenate([ab[:,[k,(k+1)%3]] for k in range(3)])
            edges,inv,n=np.unique(np.sort(xy,1),axis=0,return_inverse=True,return_counts=True)
            assert np.all(n==2) and np.all(np.bincount(inv,weights=np.sign(xy[:,1]-xy[:,0]))==0)
            volume=np.einsum('ni,ni->',ply[:,0],np.cross(ply[:,1],ply[:,2]))/6
            assert volume>0 and len(unique)-len(edges)+len(ply)==2
            evidence[str(sign)]=dict(vertices=len(unique),edges=len(edges),faces=len(ply),orientedVolume=float(volume),unpairedEdges=0)
        # At each end of each of ten projecting laths, the wood contacts
        # the exact roof underside at multiple stations across its width.
        points=0
        laths=parts['Slope-seated barge laths']
        for side in [-1,1]:
            for y0 in [-2.435,-1.225,0.,1.225,2.435]:
                for dy in [-.034,-.009,.018,.033]:
                    y=y0+dy
                    for x in [3.951,4.15,4.239]:
                        zz=axis_hits(laths,[x*side,y],2)
                        rr=axis_hits(np.concatenate([roof,parts["Folded ridge and barge trim"]]),[x*side,y],2)
                        assert len(zz)==len(rr)==2 and abs(zz.max()-rr.min())<=2e-6
                        points+=1
                    z=4.177-.4565*abs(y)-.08
                    support=axis_hits(np.concatenate([v for k,v in parts.items() if k in
                       ['West earthen masonry','East earthen masonry','Veranda beam and cut rafters']]),[0,y,z],0)
                    assert np.any(abs(support-(side*3.95))<2e-6)
                    supported=axis_hits(laths,[0,y,z],0)
                    assert np.any(abs(supported-(side*3.95))<2e-6)
        # Trace one representative air/light channel between blades on each of six windows.
        for label,t in parts.items():
            if 'louver' not in label:continue
            facade=label.startswith(('Front','Rear'))
            outer={'Front':-1.27,'Rear':2.50,'East':3.95,'West':-3.95}[label.split()[0]]
            u=0 if facade else 1
            center=(t[:,:,u].min()+t[:,:,u].max())/2
            v=1-u
            window=np.concatenate([v for k,v in parts.items() if k.startswith(label.split()[0]+' ')])
            height=1.32 if facade else 1.33
            pitch=(1.16-.11)/10 if facade else (1.21-.11)/10
            # Ray direction in the local cross section is (1, (pitch-.018)/.114).
            slope=(pitch-.018)/.114
            # Intersect all faces in a shear making this ray horizontal.
            section=window.copy()
            section[:,:,2]-=(outer-window[:,:,v])*np.sign(outer)*slope
            z=height+.055+4.50*pitch-.023*slope
            hits=axis_hits(section,[center+.146,center+.146,z],v)
            assert not len(hits),(label,hits)
    return dict(sha256=summary['sha256'],doors=details,fullyOpenWidth=clear,stairRises=rise,stepSupportRays=75,
        floorAndHeadRays=21,pathWidth=.74,pathHeight=2.065,pathOffsetsTested=[-.04,0,.04],closedJambStopRays=24,cheekBearingRays=18,roofPitches=evidence if name=='LOD0' else None,lathSeatRays=points if name=='LOD0' else None,outwardRoofTriangles=int(top.sum()),coplanarOverlap=0)
results={n:measure(n) for n in ['LOD0','collision','LOD1','LOD2']}
assert abs(results['LOD0']['fullyOpenWidth']-results['collision']['fullyOpenWidth'])<.002
proof={}
for tag in ['West entry','East entry']:
    v=shape('LOD0')[2][tag]
    c=shape('collision')[2][tag]
    info=[]
    for isBack,ring in [(False,v[-312:-168]),(True,v[-144:])]:
        assert len(ring)==144
        volume=np.einsum('ni,ni->',ring[:,0],np.cross(ring[:,1],ring[:,2]))/6
        assert volume>0
        def pulled(t):
            d=t[:,:,2]-1.075
            return t[(d < -.04002 if isBack else d > .04002).any(1)]
        a,b=pulled(v),pulled(c)
        low,high=a.min((0,1)),a.max((0,1))
        lo,hi=b.min((0,1)),b.max((0,1))
        assert (lo<=low+2e-6).all() and (hi>=high-2e-6).all()
        assert np.max(np.r_[low-lo,hi-high])<.002,(tag,isBack,low-lo,hi-high)
        info.append(dict(roomSide=isBack,ringFaces=len(ring),ringPositiveVolume=float(volume),
            meshBounds=[low.tolist(),high.tolist()],colliderBounds=[lo.tolist(),hi.tolist()]))
    proof[tag]=info
results['hardwareProxy']=proof
scratch=Path(os.environ.get('BARIND_INTERMEDIATES',BASE/'benchmark'))
im=np.asarray(Image.open(scratch/'edit-proof.png')).astype(float)
gold=np.asarray(Image.open(BASE/'render'/'front.png')).astype(float)
pix=(im[:,:,3]>=128)&(gold[:,:,3]>=128)
err=abs(im[pix,:3]-gold[pix,:3]).mean()
assert err<16
results['editable']=dict(sha256=hashlib.sha256((BASE/'model'/'Barind.blend').read_bytes()).hexdigest(),
    frontDifference=float(err),comparison='Reopened 16-sample Blender file versus GLB 96-sample front, mean absolute 8-bit sRGB over common opaque area')
(BASE/'benchmark'/'clearance.json').write_text(json.dumps(results,indent=2)+'\n')
print('All sweeps, routes, air passages and overlaps passed',results['LOD0'])
