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
    a=np.array([-.52,-1.45,.525])+1e-6
    b=np.array([.52,-.51,2.62])-1e-6
    assert not np.any(np.all((lo<b)&(hi>a),axis=1))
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
        near=yy[:,index].min(2)-allowance<=-1.03
        limit=guide[:,index].max(2)[near].max()
        assert guide.min()>allowance and guide.max()+allowance<.65
        assert limit+allowance<.52
        assert yy.min()-allowance>-1.45 and yy.max()+allowance<-.51
        assert vertices[:,2].min()>=.525-1e-6 and vertices[:,2].max()<=2.62+1e-6
        seat=np.isclose(vertices[:,2],.525)|np.isclose(vertices[:,2],2.62)
        assert not seat.any() or np.allclose(np.hypot(u[seat],v[seat]),.011,rtol=1e-4)
        if name=='LOD0':assert seat.sum()==24
        details[item['name']]=dict(degrees=[0,item['degreesOpenY']],sampleCount=len(theta),
            radius=float(rmax),continuousBound=float(allowance),minimumCenterClearanceBound=float(guide.min()-allowance),
            minimumJambClearanceBound=float(.52-limit-allowance),openHalfClearance=float(guide[-1].min()),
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
    free([-.37,-3.4,.525],[.37,1.94,2.59])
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
        floorAndHeadRays=21,pathWidth=.74,pathHeight=2.065,outwardRoofTriangles=int(top.sum()),coplanarOverlap=0)
results={n:measure(n) for n in ['LOD0','collision','LOD1','LOD2']}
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
