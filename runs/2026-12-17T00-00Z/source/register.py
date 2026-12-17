"""Rectify the independent generated scale of each facade onto a surveyed *design* grid.
No generated features are erased, composited or re-painted. View extents include projections.
"""
import hashlib,json,subprocess
from PIL import Image
import numpy as np
from mesh import BASE
raw=BASE/'reference'/'raw'
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert digest(raw/'ortho-sheet.png')=='8d6e6c7de01f51f4214b58f1980193beeeac138f16aeafa42a4b15b56bcbc25c'
info={
'front':('b164de5d9b77138d6e36b6f08bfd5c6669a112e5cc9a69058078d2eccb183b3f',[-.165,6.165,0,7.4],[
 ('West wall',[14,620],[0,.35]),('East wall',[461,620],[6,.35]),('Slab top',[232,353],[3,3.35]),
 ('Rolling shutter lower edge',[174,474],[2.185,2.195]),('Entry centre',[380,430],[4.935,2.55]),
 ('Left hood',[135,141],[1.65,5.79]),('Right hood',[345,141],[4.4,5.79])]),
'right':('64a10e446b9c91d479901b49268de42436a274970ba86a065f800695209a6c4e',[-.95,10.165,0,7.4],[
 ('Street wall',[73,619],[0,.38]),('Back wall',[942,619],[10,.38]),('Lower window',[781,412],[8.165,2.63]),
 ('Upper window',[781,139],[8.165,5.83]),('Downpipe',[921,253],[9.66,4.53]),('Slab top',[490,353],[4.75,3.35])]),
'top':('fa75999e1bbfd150f904eeff5de2b5bb1fe12fd4eebfffbfeda0f21b3f024229',[-.165,6.165,-.95,10.165],[
 ('Well NW',[94,190],[1.85,6.95]),('Well NE',[205,190],[4.15,6.95]),
 ('Well SW',[94,305],[1.85,4.95]),('Well SE',[205,305],[4.15,4.95]),('Parapet front',[149,600],[3,0])])}
def project(n,x,y):
    return np.array([432+72*(x-(4.61 if n=='right' else 3.10)),
                     432-72*(y-(4.61 if n=='top' else 3.70))])
result={}
for n,(sha,ext,features) in info.items():
    p=raw/(n+'.png');assert digest(p)==sha
    w,h=Image.open(p).size
    l,r,b,t=ext
    offset=np.rint(project(n,l,t)).astype(int)
    size=np.rint(project(n,r,b)).astype(int)-offset
    scale=size/[w,h]
    output=BASE/'reference'/(n+'.png')
    subprocess.run(['magick','-size','864x864','xc:none','(',str(p),'-resize',f'{size[0]}x{size[1]}!',')','-geometry',f'+{offset[0]}+{offset[1]}','-composite','-strip','-depth','8','PNG32:'+str(output)],check=True)
    boxes=Image.open(output).getchannel('A').getbbox()
    assert min(boxes)>0 and max(boxes)<864
    result[n]=dict(rawDigest=sha,cropSize=[w,h],anchorExtentMetres=ext,scaleXY=scale.tolist(),offset=offset.tolist(),
        method='Independent horizontal and vertical rescale of full alpha crop to specified metric extents. No internal warps.',
        landmarks={name:dict(original=pix,metres=real,registeredErrorPx=np.round(np.array(pix)*scale+offset-project(n,*real),2).tolist()) for name,pix,real in features})
    print(n,result[n]['scaleXY'],{k:v['registeredErrorPx'] for k,v in result[n]['landmarks'].items()})
(BASE/'benchmark'/'registration.json').write_text(json.dumps(result,indent=2)+'\n')
