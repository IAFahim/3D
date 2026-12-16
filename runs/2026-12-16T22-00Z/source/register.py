"""Fit exactly one scaling coefficient per generated image; report, never hide, the residual."""
import json, subprocess, hashlib, argparse
import numpy as np
from PIL import Image
from mesh import BASE
parser=argparse.ArgumentParser()
parser.add_argument('--true-top',action='store_true',help='Use separately generated top reference with its measured landmarks in top-input.json')
parser.add_argument('--true-right',action='store_true',help='Use separately generated right reference with its measured landmarks in right-input.json')
args=parser.parse_args()
refs=BASE/'reference'
raw=refs/'raw'/'ortho-sheet.png'
assert hashlib.sha256(raw.read_bytes()).hexdigest()=='aa5fafe4233f7e4cafb81b7dee2f0990e3f7d8c1167a6d158545caae673ad3c6'
assert Image.open(raw).size==(2172,724)
# Source positions measured on the untouched alpha and drawing; targets are
# exported camera-space dimensions of the model rather than a fit by RGB.
data={
 'front':(raw,[0,0,727,724],[
    ('ridge left',[39,181],[43,191]),('ridge right',[692,181],[766,191]),
    ('edge of main roof',[363,294],[405,315]),('veranda beam underside',[365,346],[405,376]),
    ('left outside post center',[72,509],[86,549]),('right outside post center',[657,509],[724,549]),
    ('door top left',[300,354],[334,386]),('door top right',[429,354],[476,386]),
    ('left shutter sill',[174,456],[197,496]),('right shutter sill',[555,456],[613,496]),
    ('plinth bottom left',[53,577],[65,620]),('plinth bottom right',[680,577],[744,620])]),
 'right':(raw,[727,0,728,724],[
    ('ridge apex',[1188,172],[506,191]),('rear roof eave',[1425,282],[776,314]),
    ('main roof front edge',[950,280],[235,315]),('front lean-to edge',[831,323],[107,360]),
    ('front wall lower edge',[969,529],[263,574]),('rear wall lower edge',[1403,529],[749,574]),
    ('window sill',[1188,453],[506,496]),('window head',[1188,351],[506,391]),
    ('porch post center',[851,423],[124,477]),('bottom of stair',[763,577],[34,620]),
    ('plinth base rear corner',[1411,577],[760,620])]),
 'top':(raw,[1455,0,717,724],[
    ('rear roof left',[1487,63],[45,34]),('rear roof right',[2134,63],[765,34]),
    ('left end of ridge',[1486,279],[44,303]),('right end of ridge',[2135,279],[766,303]),
    ('main front roof edge',[1810,499],[405,572]),('front lean-to left',[1498,610],[57,701]),
    ('front lean-to right',[2125,610],[753,701]),('stair leading edge middle',[1790,670],[405,776])])
}
for direction,flag in [('top',args.true_top),('right',args.true_right)]:
    if not flag: continue
    doc=json.loads((refs/'raw'/(direction+'-input.json')).read_text())
    path=refs/'raw'/(direction+'.png')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==doc['sha256']
    data[direction]=(path,doc['crop'],doc['landmarks'])
report={}
for name,(raw,crop,landmarks) in data.items():
    x=np.array([p for k,p,q in landmarks],float); y=np.array([q for k,p,q in landmarks],float)
    c=np.array(crop[:2]); x-=c
    scale=np.sum((x-x.mean(0))*(y-y.mean(0)))/np.sum((x-x.mean(0))**2)
    bare=((x-x.mean(0))*(y-y.mean(0))).sum(0)/((x-x.mean(0))**2).sum(0)
    translate=y.mean(0)-x.mean(0)*scale
    w,h=crop[2:]
    left,top=np.rint(translate).astype(int)
    subprocess.run(['magick','-size','810x810','xc:none','(',str(raw),'-crop',f'{w}x{h}+{c[0]}+{c[1]}',
        '+repage','-resize',f'{scale*100:.7f}%',')','-geometry',f'{left:+d}{top:+d}','-composite',
        '-strip','-depth','8','PNG32:'+str(refs/(name+'.png'))],check=True)
    with Image.open(refs/(name+'.png')) as im:
        over=np.array(im)[:,:,3]>127
        yy,xx=np.where(over)
        clipping=min(xx.min(),yy.min(),809-xx.max(),809-yy.max())<=0
    assert not clipping, f'{name} is clipped; leave transparent framing'
    residual=np.around(x*scale+[left,top]-y,3)
    distances=np.linalg.norm(residual,axis=1)
    report[name]=dict(source=str(raw.relative_to(BASE)),crop=crop,isotropicScale=round(scale,8),unalteredScaleX=round(bare[0],8),unalteredScaleY=round(bare[1],8),
        translation=[int(left),int(top)],rmsPixels=round(float(np.sqrt((distances**2).mean())),3),
        maxPixels=round(float(distances.max()),3),distances=distances.tolist(),
        landmarks={k:dict(source=p,target=q,residualPx=r.tolist()) for (k,p,q),r in zip(landmarks,residual)})
(BASE/'benchmark'/'registration.json').write_text(json.dumps(report,indent=2)+'\n')
print({k:{a:d[a] for a in ['isotropicScale','rmsPixels','maxPixels']} for k,d in report.items()})
