"""Reopen and compare the editable, visual and collision entry with real mesh rays."""
import bpy
import hashlib
from math import atan2,degrees
from pathlib import Path
import sys
import json
import numpy as np

base=Path(__file__).resolve().parents[1]
sys.dont_write_bytecode=True
sys.path.insert(0,str(base/'source'))
from audit import axis_hits

timing=json.loads((base/'cameras.json').read_text())['entryTiming']
names=['West entry','East entry']
fps=timing['editFPS']
times=sorted(set([i/48 for i in range(97)]+[.0037,.24603,.74733,1.25267,1.75397,1.9963]))
rayOrigin=[.29,0,1.]
def measure(filename):
    path=base/'model'/filename
    edit=path.suffix=='.blend'
    if edit:
        bpy.ops.wm.open_mainfile(filepath=str(path))
        start=timing['editStartFrame']
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.context.scene.render.fps=fps
        bpy.ops.import_scene.gltf(filepath=str(path))
        hinge=bpy.data.objects['West entry hinge']
        a=hinge.animation_data
        action=a.action or next(t.strips[0].action for t in a.nla_tracks if len(t.strips))
        start,end=action.frame_range
        assert abs((end-start)/fps-2.)<2e-6,(filename,start,end,fps)
    s=bpy.context.scene
    assert s.render.fps/s.render.fps_base==fps
    objects=[bpy.data.objects[x] for x in names]
    tris=[]
    vertices=[]
    for obj in objects:
        obj.data.calc_loop_triangles()
        tris.append(np.array([t.vertices[:] for t in obj.data.loop_triangles]))
        vertices.append(np.array([(*v.co,1) for v in obj.data.vertices]))
    rows=[]
    for t in times:
        f=start+t*fps
        s.frame_set(int(f),subframe=f-int(f))
        geom=[]
        yaw=[]
        for obj,v,tri in zip(objects,vertices,tris):
            M=np.asarray(obj.matrix_world)
            pos=(v@M.T)[:,:3]
            geom.append(pos[tri])
            yaw.append(degrees(atan2(M[1,0],M[0,0])))
        width=sum(np.min(sign*g[:,:,0]) for sign,g in zip([-1,1],geom))
        hits=axis_hits(np.concatenate(geom),rayOrigin,1)
        rows.append(dict(seconds=t,frame=f,yawDegrees=yaw,widthMetres=float(width),
                         rayStopsMetres=hits.tolist(),rayObstructed=bool(len(hits))))
    return dict(sha256=hashlib.sha256(path.read_bytes()).hexdigest(),rows=rows)
results={n:measure(n) for n in ['Barind.blend','interactive.glb','interactive-collision.glb']}
baseEdit,skin,collision=[r['rows'] for r in results.values()]
yawError=visualGap=proxyGap=0.
for e,v,c in zip(baseEdit,skin,collision):
    expected=90*min(e['seconds'],2-e['seconds'])
    yawError=max(yawError,*(abs(angle-target)
        for r in [e,v,c] for angle,target in zip(r['yawDegrees'],[expected,-expected])))
    visualGap=max(visualGap,abs(e['widthMetres']-v['widthMetres']))
    proxyGap=max(proxyGap,abs(c['widthMetres']-v['widthMetres']))
    assert e['rayObstructed']==v['rayObstructed']==c['rayObstructed'],(e,v,c)
assert yawError<2e-5 and visualGap<1e-6 and proxyGap<.008,(yawError,visualGap,proxyGap)
for t in [0,.25,.75,1,1.25,1.75,2]:
    index=times.index(t)
    assert baseEdit[index]['rayObstructed']==(t!=1),(t,baseEdit[index])
payload=dict(hardwareRayXYZ=rayOrigin,rayDirection='+Y',sampleCount=len(times),
    maximumAngleErrorDegrees=yawError,maximumEditableToVisualOpeningErrorMetres=visualGap,
    maximumVisibleToCollisionOpeningErrorMetres=proxyGap,files=results)
(base/'benchmark'/'entry-parity.json').write_text(json.dumps(payload,indent=2)+'\n')
print('entry parity',len(times),yawError,visualGap,proxyGap)
