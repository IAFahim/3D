"""Compare the same actual GLB surface/material rays before and after fixing the hinge."""
import hashlib, json, sys
from pathlib import Path
import numpy as np
from probes import triangles, ray, BASE, HINGE_HEIGHTS

if __name__=='__main__':
    earlier=Path(sys.argv[1]);revision=BASE/'model'/'LOD0.glb'
    assert hashlib.sha256(earlier.read_bytes()).hexdigest()=='a198f9f11b5b87d00c015b980f50defd21804c707e424e66ac268525f98272d5'
    report={}
    for kind,model in [('round3',earlier),('round4',revision)]:
        groups,material=triangles('LOD0',model)
        a,m=np.concatenate(list(groups.values())),np.concatenate(list(material.values()))
        report[kind]=dict(sha256=hashlib.sha256(model.read_bytes()).hexdigest(),mountSurface=[])
        for side in [-1,1]:
            for y in HINGE_HEIGHTS:
                distance,materialId=min((ray(a[m==key],(side*.7015,y+.041,2.656),(side,0,0)),key) for key in np.unique(m))
                assert materialId==('frame' if kind=='round3' else 'hinge'),(side,y,distance,materialId)
                assert abs(distance-(.0035 if kind=='round3' else .0015))<1e-6
                report[kind]['mountSurface'].append(dict(side=side,elevationM=y+.041,
                    rayOrigin=[side*.7015,y+.041,2.656],rayDirection=[side,0,0],firstHitM=round(float(distance),6),paletteInk=materialId))
    (BASE/'benchmark'/'hinge-before-after.json').write_text(json.dumps(report,indent=2)+'\n')
    print('The exact R3 mesh shows wood in all six mounting rays. R4 shows steel 2 mm nearer in all six.')
