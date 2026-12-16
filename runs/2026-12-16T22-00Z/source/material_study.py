"""Same-window colour measurements to keep a material tweak honest (sRGB, not calibration)."""
import sys, json
from pathlib import Path
import numpy as np
from PIL import Image
from mesh import BASE

if __name__=='__main__':
    paths=dict(generated=BASE/'reference'/'front.png',previous=Path(sys.argv[1]),revision=BASE/'render'/'front.png')
    rects=dict(door=(343,399,467,560),masonry=(107,506,252,560),louver=(151,393,242,492))
    stats={}
    for name,path in paths.items():
        stats[name]={}
        a=np.array(Image.open(path))
        for component,(x,y,w,h) in rects.items():
            px=a[y:h,x:w].reshape(-1,4)
            px=px[px[:,3]>=250,:3]
            assert len(px)>1000
            stats[name][component]=dict(rgbMedian=np.median(px,axis=0).tolist(),
                rgbMean=np.round(np.mean(px,axis=0),2).tolist(),redStdDev=round(float(px[:,0].std()),3),
                pixelCount=len(px))
    (BASE/'benchmark'/'front-material-study.json').write_text(json.dumps(dict(roiLtrb=rects,srgb=stats),indent=2)+'\n')
    print(stats)
