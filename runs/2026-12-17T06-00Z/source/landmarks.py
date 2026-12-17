"""Independent landmark comparison on supplied reference and re-imported mesh renders."""
from PIL import Image
import numpy as np, json
from pathlib import Path
base=Path(__file__).resolve().parents[1]
def frame(folder,name):
    return np.asarray(Image.open(base/folder/(name+'.png'))).astype(int)
def span(mask):
    x=np.where(mask)[0]
    return [int(x.min()),int(x.max())]
def evidence(folder):
    result={}
    for k,n,x0,x1 in [('front','left',200,310),('front','door',375,490),('front','right',564,675),('right','gable',397,519)]:
        p=frame(folder,k)
        r,g,b,a=p.transpose(2,0,1)
        teal=(g>r+6)&(b>r+5)&(a>=128)
        m=teal[:,x0:x1]
        x=[v+x0 for v in span(m.sum(0)>10)]
        y=span(m.sum(1)>20)
        obj=dict(x=x,y=y)
        if n!='door':
            v=p[y[0]+3:y[1]-1,x[0]+6:x[0]+22,1].mean(1)
            minima=[i+y[0]+3 for i in range(1,len(v)-1) if v[i-1]>v[i]<=v[i+1]]
            obj.update(bladeMinima=minima,medianPitch=float(np.median(np.diff(minima))))
        result[n]=obj
    alpha=frame(folder,'top')[:,:,3]>=128
    result['exposedStairsX']=span(alpha[530:].sum(0)>18)
    result['roofY']=span(alpha[:,200:250].sum(1)>40)
    right=frame(folder,'right')[:,:,3]>=128
    result['ridgeAndBaseY']=span(right.sum(1)>0)
    result['rightEaveTipsX']=span(right[294:325,:].sum(0)>0)
    result['sideNosingAt196_218_241']=[int(np.where(right[463:,x])[0][0]+463) for x in [196,218,241]]
    f=frame(folder,'front')[:,:,3]>=128
    result['frontGroundAt150_432_704']=[int(np.where(f[:,x])[0][-1]) for x in [150,432,704]]
    result['gableEaveTopY_at233_630']=[int(np.where(right[:330,x])[0][0]) for x in [233,630]]
    front=frame(folder,'front')
    row=front[:,397:464,0].mean(1)
    leads=[i for i in range(484,522) if row[i]-min(row[i-1],row[i-2])>=35]
    groups=np.split(leads,np.where(np.diff(leads)>1)[0]+1)
    assert len(groups)==3
    result['frontThreeNosingPeaks']=[int(g[np.argmax(row[g])]) for g in groups]
    side=frame(folder,'right')[:,294:307]
    wood=(side[:,:,0].mean(1)<130)&(side[:,:,3].mean(1)>=128)
    wood[:300]=False;wood[332:]=False
    result['sidePorchBeamY_at294_307']=span(wood)
    return result
data={folder:evidence(folder) for folder in ('reference','render')}
a,b=data['reference'],data['render']
assert np.max(abs(np.asarray(a['frontThreeNosingPeaks'])-b['frontThreeNosingPeaks']))<=1
assert np.max(abs(np.asarray(a['sidePorchBeamY_at294_307'])-b['sidePorchBeamY_at294_307']))<=1
print(data)
(base/'benchmark'/'landmarks.json').write_text(json.dumps(data,indent=2)+'\n')
