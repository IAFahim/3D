"""Openings, gables, beams and leaf sweeps against the exported triangles."""
import math, json, struct
from pathlib import Path
import numpy as np
from mesh import BASE,Mesh
from build import JAMB, HINGE_X, HINGE_IN, KNUCKLE_R, BORE_R, PIN_R, HINGE_HEIGHTS, D, HEAD, FLOOR, FRONT, palette
from benchmark import gltf

def triangles(name,exact=None):
    file=Path(exact) if exact is not None else BASE/'model'/f'{name}.glb'
    blob=file.read_bytes()
    n=struct.unpack_from('<I',blob,12)[0]
    doc=json.loads(blob[20:20+n])
    raw=memoryview(blob)[28+n:]
    def data(k):
        a=doc['accessors'][k]
        v=doc['bufferViews'][a['bufferView']]
        t={5126:'<f4',5123:'<u2',5125:'<u4'}[a['componentType']]
        return np.frombuffer(raw,t,count=a['count']*(3 if a['type']=='VEC3' else 1),
            offset=v.get('byteOffset',0)+a.get('byteOffset',0))
    mesh=doc['meshes'][0]
    pos=data(mesh['primitives'][0]['attributes']['POSITION']).reshape(-1,3)
    idx=data(mesh['primitives'][0]['indices'])
    starts=mesh['extras']['startIndexByComponent']+[['end',len(idx)]]
    tri={k:pos[idx[a:b]].reshape(-1,3,3).astype(float)
        for (k,a),(_,b) in zip(starts,starts[1:])}
    if name=='collision':return tri,{k:np.zeros(len(v),dtype='U16') for k,v in tri.items()}
    m=Mesh();palette(m)
    inks={(x,y,*c):k for k,(x,y,c) in m.paint.items()}
    (_,_,uv,col),_,_,_=gltf(file)
    codes=np.column_stack([np.floor(uv*128).astype(int),col[:,:3]])
    colors={k:np.array([inks[tuple(codes[i])] for i in idx[a:b:3]])
        for (k,a),(_,b) in zip(starts,starts[1:])}
    return tri,colors
def ray(ts,origin,direction):
    o,d=np.array(origin),np.array(direction)
    v=ts[:,0]; e=ts[:,1]-v;f=ts[:,2]-v;p=np.cross(d,f)
    det=np.sum(e*p,axis=1)
    ix=(abs(det)>1e-8)
    p,v,f,e,det=p[ix],v[ix],f[ix],e[ix],det[ix]
    q=np.cross(o-v,e)
    u=np.sum((o-v)*p,axis=1)/det; w=q@d/det;t=np.sum(f*q,axis=1)/det
    hits=t[(u>=-1e-6)&(w>=-1e-6)&(u+w<=1+1e-6)&(t>=1e-7)]
    return min(hits,default=float('inf'))
def sweep(groups,inks,move):
    records=[]
    for name,s in [('Door leaf L',-1),('Door leaf R',1)]:
        v=groups[name]
        pivot=np.array([s*HINGE_X,FLOOR,D-HINGE_IN])
        q=v-pivot
        dx=s*q[:,:,0];back=-q[:,:,2]

        swept_outer=HINGE_X+np.where((dx>0)&(back>0),np.hypot(dx,back),np.maximum(dx,back))
        swept_inner=HINGE_X+np.where((dx<0)&(back<0),-np.hypot(dx,back),np.minimum(dx,back))
        center=float(swept_inner.min());jamb=float(JAMB-swept_outer.max())
        assert center>.002 and jamb>.0029,(name,center,jamb)
        assert v[:,:,1].min()>FLOOR and v[:,:,1].max()<HEAD-.025
        rec=dict(name=name,minMidlineClearanceM=center,minJambClearanceM=jamb)
        if 'Exposed hinge pins' in groups:
            hinge=inks[name]=='hinge';body=q[~hinge]
            fixed=groups['Surface-mounted jamb hinge plates and fixed knuckles']
            fixed=fixed[np.all(s*fixed[:,:,0]>0,axis=1)]
            axisMetal=fixed[np.min(s*fixed[:,:,0],axis=1)<.703-1e-6]
            attached=fixed[np.min(s*fixed[:,:,0],axis=1)>=.703-1e-6]
            assert np.max(s*body[:,:,0])<=.005001 and np.min(body[:,:,2])>=.010-1e-6
            assert len(axisMetal) and len(attached)
            assert  .703-1e-6<=np.min(s*attached[:,:,0])<.703+1e-6
            assert np.max(swept_outer)<.703-.0009
            assert BORE_R*math.cos(math.pi/8)>PIN_R+.0001
            for z in HINGE_HEIGHTS:
                ys=q[hinge,:,1]+FLOOR
                moving=ys[(ys.min(1)>z-.001)&(ys.max(1)<z+.091)]
                ears=axisMetal[:,:,1]
                nearby=ears[(ears.min(1)>z-.001)&(ears.max(1)<z+.091)]
                low=nearby[nearby.max(1)<=z+.045]
                high=nearby[nearby.min(1)>z+.045]
                assert len(low)>0 and len(high)>0 and len(moving)>0
                assert moving.min()-low.max()>.00099 and high.min()-moving.max()>.00099
            rec.update(minPlateClearanceM=float(.703-swept_outer.max()),
                angularRadialClearanceM=float(BORE_R*math.cos(math.pi/8)-PIN_R),
                earAxisGapM=.001)
        if move:
            x,z=q[:,:,0].copy(),q[:,:,2].copy()
            q[:,:,0]=-s*z;q[:,:,2]=s*x
            groups[name]=q+pivot
        records.append(rec)
    return records

if __name__=='__main__':
    all_stats={}
    for variant in ['LOD0','collision']:
        groups,assigned=triangles(variant)
        ts=np.concatenate(list(groups.values()))
        blocked=[]
        for side in [-1,1]:
            for y,z in [(4,.25),(4,-.25),(3.9,1.1),(3.9,-1.1),(4.25,.4),(4.25,-.4)]:
                hit=ray(ts,(side*5,y,z),(-side,0,0))
                assert 1.35<hit<1.42,(variant,side,y,z,hit)
                blocked.append(round(float(hit),7))
        beam=FLOOR+ray(ts,(.01,FLOOR+.1,-FRONT),(0,1,0))+.1
        assert abs(beam-2.72)<1e-5,(variant,beam)
        gable_cap=ts[np.all(np.abs(ts[:,:,2])<1e-6,axis=1)]
        pitch_seam=gable_cap[np.all(gable_cap[:,:,1]>=4.731,axis=1)]
        if variant=='LOD0':
            span=np.ptp(pitch_seam[:,:,0],axis=1)
            assert sum(span<.2)==0,(len(pitch_seam),sum(span<.2))
        separation={};pulls=[];hingeWitnesses=[]
        if variant=='LOD0':
            for k,t in groups.items():
                if 'Main gable' in k:
                    clear=2.70-t[:,:,2].max()
                    assert clear>.0099,(k,clear)
                    separation[k]=float(clear)
            for s in [-1,1]:
                leaf=groups['Door leaf L' if s<0 else 'Door leaf R']
                d=[ray(leaf,(s*x,y,2.50),(0,0,1)) for x,y in [(.12,1.45),(.12,1.50),(.19,1.45)]]
                assert abs(d[0]-.216)<1e-6 and abs(d[1]-.187)<1e-6 and abs(d[2]-.187)<1e-6,(s,d)
                pulls.append(dict(leafSign=s,pocketDepthM=round(float(d[0]-d[1]),6),
                     barThicknessM=.010,pocketWidthM=.096,pocketHeightM=.170,clearanceBehindGripM=.019))
            for s in [-1,1]:
                axis=D-HINGE_IN
                colors=np.concatenate(list(assigned.values()))
                assert len(colors)==len(ts)
                for z in HINGE_HEIGHTS:
                    # First, separate sightlines to fixed metal overlay and adjacent exposed timber.
                    d1=ray(ts,(s*.7015,z+.041,2.656),(s,0,0))
                    steel=ray(ts[colors=='hinge'],(s*.7015,z+.041,2.656),(s,0,0))
                    d2=ray(ts[colors=='frame'],(s*.7015,z+.117,2.656),(s,0,0))
                    assert abs(d1-.0015)<1e-6 and abs(d1-steel)<1e-6 and abs(d2-.0035)<1e-6,(s,z,d1,steel,d2)
                    # Then visible pin head, fixed knuckle, and moving knuckle along actual inward sightlines.
                    seg=np.array([ray(ts,(s*HINGE_X,y,axis-.025),(0,0,1)) for y in [z+.098,z+.010,z+.045]])
                    assert np.all(np.isfinite(seg)) and np.allclose(seg,[.0202,.016,.016],atol=.00008),(s,z,seg)
                    assert abs(ray(ts[colors=='pin'],(s*HINGE_X,z+.098,axis-.025),(0,0,1))-seg[0])<1e-6
                    for y,rho in [(z+.010,seg[1]),(z+.045,seg[2])]:
                        assert abs(ray(ts[colors=='hinge'],(s*HINGE_X,y,axis-.025),(0,0,1))-rho)<1e-6
                    hingeWitnesses.append(dict(side=s,heightM=z,
                        firstExposedPlateM=d1,neighborWoodM=d2,exposedHeadAndKnucklesM=seg.tolist()))
        doors=sweep(groups,assigned,True)
        opened=np.concatenate(list(groups.values()))
        witness=[]
        for x in [-.54,-.43,-.25,-.02,.02,.25,.43,.54]:
            for y in [.60,1.20,1.50,1.8,2.39,2.50]:
                shut=ray(ts,(x,y,4.23),(0,0,-1))
                open_gap=ray(opened,(x,y,4.23),(0,0,-1))
                assert 1.42<shut<1.60 and open_gap>5,(variant,x,y,shut,open_gap)
                witness.append([x,y,round(float(shut),6),round(float(open_gap),6) if np.isfinite(open_gap) else None])
        all_stats[variant]=dict(gableHits=blocked,beamUndersideM=round(beam,6),
            leafSweep=doors,closedVsOpenLongitudinalRays=witness,mainTimberSeparationAlongGLBZ_M=separation,recessedInsidePulls=pulls,hingeWitnesses=hingeWitnesses,shortRoofMedianEndCaps=int(sum(np.ptp(pitch_seam[:,:,0],axis=1)<.2)))
    (BASE/'benchmark'/'physical-probes.json').write_text(json.dumps(all_stats,indent=2)+'\n')
    print({k:(len(v['gableHits']),v['beamUndersideM'],v['leafSweep'],len(v['closedVsOpenLongitudinalRays']),v['shortRoofMedianEndCaps']) for k,v in all_stats.items()})
