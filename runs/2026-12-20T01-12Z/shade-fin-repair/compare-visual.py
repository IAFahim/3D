import numpy as np,json
from PIL import Image
from pathlib import Path
p=Path(__file__).parent;results={}
for view,roi in [('overview',(400,480,469,553)),('fin-detail',(122,235,516,350)),('fin-isolated',(89,170,390,270))]:
 a=np.array(Image.open(p/('original-'+view+'.png')));b=np.array(Image.open(p/('candidate-'+view+'.png')));d=np.max(np.abs(a[:,:,:3].astype('int16')-b[:,:,:3]),axis=2);x0,y0,x1,y1=roi;m=np.zeros(d.shape,bool);m[y0:y1,x0:x1]=True
 item={'shape':list(a.shape),'alpha_exact':bool(np.array_equal(a[:,:,3],b[:,:,3])),'rgb_exact_count':int((d==0).sum()),'total':int(d.size),'roi_xyxy_exclusive':list(roi)}
 for n,q in [('inside',m),('outside',~m)]:
  s=d[q];item[n]={'count':int(s.size),'mean_max_channel_diff':float(s.mean()),'equal_count':int((s==0).sum()),'gt8':int((s>8).sum()),'gt20':int((s>20).sum()),'max':int(s.max())}
 for t in [8,20,40]:
  y,x=np.where(d>t);item['threshold_'+str(t)]={'count':int(len(x)),'bounds_xyxy_inclusive':[int(x.min()),int(y.min()),int(x.max()),int(y.max())] if len(x) else None}
 results[view]=item
(p/'visual-comparison.json').write_text(json.dumps(results,indent=2,sort_keys=True)+'\n')
print(json.dumps(results,sort_keys=True))
