from PIL import Image
import numpy as np
for v in ['detail','full']:
 a=np.array(Image.open('base-'+v+'.png'));b=np.array(Image.open('candidate-'+v+'.png'));assert np.array_equal(a[:,:,3],b[:,:,3])
 print(v,'alpha exact')
 if v=='detail':
  q=np.max(a[178:182,:,:3],axis=2)<10;qq=np.max(b[178:182,:,:3],axis=2)<10;bright=np.min(b[178:182,:,:3],axis=2)>40
  print('seam ROI rows178–181 dark',int(q.sum()),int(qq.sum()),'brightened',int(np.sum(q&bright)))
  assert (q.sum(),qq.sum(),np.sum(q&bright))==(947,0,947)
 d=np.max(np.abs(a[:,:,:3].astype(int)-b[:,:,:3].astype(int)),2)
 for t in [10,50,100]:
  y,x=np.where(d>t);print(t,len(x),tuple(int(i) for i in [x.min(),y.min(),x.max(),y.max()]) if len(x) else None)
 if v=='detail':
  y,x=np.where(d>100);assert (x.min(),y.min(),x.max(),y.max())==(0,178,479,181)
 else:assert not (d>100).any()
print('PASS localized visual repair; no image-wide equivalence claim')
