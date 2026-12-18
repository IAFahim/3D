"""Intersect exact exported face triangles. Exclude opposing solid contacts and zero-area edge touches."""
import hashlib, json, sys
from collections import defaultdict
from pathlib import Path
import numpy as np
from probes import triangles, BASE, HINGE_HEIGHTS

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

def ray_first(a,o):
    # +Y ray, physical right-/left-hand hinge vertices remain in the exact GLB.
    q=a-np.array(o)
    e=q[:,1]-q[:,0]; f=q[:,2]-q[:,0]
    cross=np.cross(np.array([0.,1.,0.]),f)
    det=np.einsum('ij,ij->i',cross,e)
    pairs=[]
    for i in np.where(np.abs(det)>1e-10)[0]:
        b=-q[i,0]
        u=np.dot(b,cross[i])/det[i]
        if not -1e-8<=u<=1+1e-8:continue
        r=np.cross(b,e[i]);v=r[1]/det[i]
        if v< -1e-8 or u+v>1+1e-8:continue
        t=np.dot(f[i],r)/det[i]
        if t>1e-7:pairs.append((float(t),int(i)))
    first=min(t for t,i in pairs)
    return dict(firstHitM=round(first,8),triangles=[i for t,i in pairs if abs(t-first)<2e-7])

if __name__=='__main__':
    earlier=Path(sys.argv[1]);assert hashlib.sha256(earlier.read_bytes()).hexdigest()=='e959093396d57b54a15f7d410b9e157f76432c6ef5232dda03d8928e82700a42'
    revis=BASE/'model'/'LOD0.glb'
    report={}
    for tag,file in [('round4',earlier),('round5',revis)]:
        groups,inks=triangles('LOD0',file)
        a=np.concatenate(list(groups.values()))
        ids=np.concatenate([np.repeat(k,len(v)) for k,v in groups.items()])
        colors=np.concatenate(list(inks.values()))
        out=scan(a)
        mounted='Surface-mounted jamb hinge plates and fixed knuckles'
        hardware=(colors=='hinge')
        fixed=[[i,j,t] for i,j,t in out if ids[i]==mounted and ids[j]==mounted]
        leaf=[[i,j,t] for i,j,t in out if ids[i].startswith('Door leaf') and ids[i]==ids[j] and hardware[i] and hardware[j]]
        results=dict(sha256=hashlib.sha256(file.read_bytes()).hexdigest(),fixedConnectorPairs=fixed,movingConnectorPairs=leaf,
                     allOtherSameFacingPairs=len(out)-len(fixed)-len(leaf),otherKinds={})
        for i,j,area in out:
            if [i,j,area] in fixed or [i,j,area] in leaf:continue
            name=' / '.join(sorted([str(ids[i]),str(ids[j])]))
            results['otherKinds'][name]=results['otherKinds'].get(name,0)+1
        for key,x,z in [('fixed',.7001,2.6773),('moving',.6791,2.6834)]:
            results[key+'Witnesses']=[]
            for s in (-1,1):
                for base in HINGE_HEIGHTS:
                    o=[s*x,base-.021,z]
                    results[key+'Witnesses'].append(dict(rayOrigin=o,**ray_first(a,o)))
        report[tag]=results
        print(tag,len(fixed),len(leaf),results['allOtherSameFacingPairs'],
            [q['triangles'] for q in results['fixedWitnesses']],[q['triangles'] for q in results['movingWitnesses']],flush=True)
    report['round5']['allMeshes']={}
    for name in ['LOD0','LOD1','LOD2','collision']:
        trianglesByPart,_=triangles(name)
        exact=np.concatenate(list(trianglesByPart.values()))
        pairs=scan(exact)
        report['round5']['allMeshes'][name]=dict(triangles=len(exact),sameFacingPositiveAreaPairs=len(pairs))
        assert not pairs,(name,pairs)
    report['policy']=dict(maxPlaneDistanceM=2e-7,minAreaM2=1e-9,
        tested='Same-facing, positive-area, coplanar exact exported float32 triangles; edge touches and opposing contacts excluded')
    (BASE/'benchmark'/'hinge-coplanarity.json').write_text(json.dumps(report,indent=2)+'\n')
    assert len(report['round4']['fixedConnectorPairs'])==96
    assert len(report['round4']['movingConnectorPairs'])==30
    assert not report['round5']['fixedConnectorPairs'] and not report['round5']['movingConnectorPairs']
    assert report['round5']['allOtherSameFacingPairs']==0
    assert all(len(r['triangles'])==1 for k in ['fixedWitnesses','movingWitnesses'] for r in report['round5'][k])
