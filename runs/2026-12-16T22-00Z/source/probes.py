"""Openings, gables, beams and leaf sweeps against the exported triangles."""
import math, json, struct
import numpy as np
from mesh import BASE
from build import JAMB, HINGE_IN, D, HEAD, FLOOR, FRONT

def triangles(name):
    blob=(BASE/'model'/f'{name}.glb').read_bytes()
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
    return {k:pos[idx[a:b]].reshape(-1,3,3).astype(float)
        for (k,a),(_,b) in zip(starts,starts[1:])}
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
def sweep(g,move):
    gap=[]
    for name,s in [('Door leaf L',-1),('Door leaf R',1)]:
        v=g[name]
        pivot=np.array([s*JAMB,FLOOR,D-HINGE_IN])
        q=v-pivot
        radius=np.hypot(q[:,:,0],q[:,:,2])
        # Relative inward-coordinate <= 0 in authoring Y => GLB Z > 0,
        # and X always inward of the jamb. A rotation to 90 degrees
        # keeps every vertex inside its half of the opening and outside the jamb.
        center=JAMB-radius.max()
        jamb=min(float((-s*q[:,:,0]).min()),float(q[:,:,2].min()))
        at_axis=(np.abs(q[:,:,0])<=.0002)&(np.abs(q[:,:,2])<=.0002)
        assert center>.002 and jamb>=-1e-6,(name,center,jamb)
        assert np.all(-s*q[:,:,0]>=-1e-6) and np.all(q[:,:,2]>=-1e-6)
        assert all(any(lo<z+.51<hi for lo,hi in [(x+.018,x+.072) for x in [.74,1.57,2.27]])
                   for z in q[:,:,1][at_axis]),(name,'only hinge tongues may contact the axis')

        assert v[:,:,1].min()>FLOOR and v[:,:,1].max()<HEAD-.025
        gap.append(dict(name=name,guaranteedCenterClearanceM=float(center),guaranteedJambClearanceExceptHingeContactM=max(0,jamb)))
        if move:
            x,z=q[:,:,0].copy(),q[:,:,2].copy()
            q[:,:,0]=-s*z;q[:,:,2]=s*x
            g[name]=q+pivot
    return gap

if __name__=='__main__':
    all_stats={}
    for variant in ['LOD0','collision']:
        groups=triangles(variant)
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
        separation={};pulls=[]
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
            mates=groups['Frame-side hinge mates']
            for s in [-1,1]:
                local=mates[s*mates[:,:,0].mean(1)>0]
                assert abs((s*local[:,:,0]).min()-JAMB)<1e-6
                for z in [.74,1.57,2.27]:
                    d=ray(local,(s*(JAMB+.006),z+.008,D-HINGE_IN+.024),(0,0,-1))
                    assert .01<d<.03,(s,z,d)
        doors=sweep(groups,True)
        opened=np.concatenate(list(groups.values()))
        witness=[]
        for x in [-.54,-.43,-.25,-.02,.02,.25,.43,.54]:
            for y in [.60,1.20,1.50,1.8,2.39,2.50]:
                shut=ray(ts,(x,y,4.23),(0,0,-1))
                open_gap=ray(opened,(x,y,4.23),(0,0,-1))
                assert 1.42<shut<1.60 and open_gap>5,(variant,x,y,shut,open_gap)
                witness.append([x,y,round(float(shut),6),round(float(open_gap),6) if np.isfinite(open_gap) else None])
        all_stats[variant]=dict(gableHits=blocked,beamUndersideM=round(beam,6),
            leafSweep=doors,closedVsOpenLongitudinalRays=witness,mainTimberSeparationAlongGLBZ_M=separation,recessedInsidePulls=pulls,shortRoofMedianEndCaps=int(sum(np.ptp(pitch_seam[:,:,0],axis=1)<.2)))
    (BASE/'benchmark'/'physical-probes.json').write_text(json.dumps(all_stats,indent=2)+'\n')
    print({k:(len(v['gableHits']),v['beamUndersideM'],v['leafSweep'],len(v['closedVsOpenLongitudinalRays']),v['shortRoofMedianEndCaps']) for k,v in all_stats.items()})
