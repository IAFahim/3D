from PIL import Image
import numpy as np
for v in ('front','right','top'):
 a=np.array(Image.open(v+'-cpu-base.png'));b=np.array(Image.open(v+'-cpu-batten.png'))
 c=np.any(a!=b,2);rgb=np.max(np.abs(a[:,:,:3].astype(int)-b[:,:,:3].astype(int)),2)
 print(v,'alpha_changed',int(np.sum(a[:,:,3]!=b[:,:,3])),'rgba_changed',int(c.sum()),'rgb_gt_2',int((rgb>2).sum()),'rgb_gt_8',int((rgb>8).sum()),'mae',float(np.abs(a.astype(int)-b.astype(int)).mean()))
 for thresh in (2,8,25):
  ys,xs=np.where(rgb>thresh)
  print(thresh,tuple(int(i) for i in (xs.min(),ys.min(),xs.max(),ys.max())) if len(xs) else 'empty')
 if v=='front':
  ys,xs=np.where(rgb>2);assert xs.min()>=588 and xs.max()<=591 and ys.min()>=319 and ys.max()<=493
  outside=np.max(np.abs(a.astype(int)-b.astype(int)),2);outside[319:494,588:592]=0;print("outside_strip",int((outside!=0).sum()),int(outside.max()));assert outside.max()<=2
 if v=='right':
  assert np.array_equal(a[:,:,3],b[:,:,3])
  for y in (230,275,350,425,480):
   l=a[y,345:368,:3].mean(1);r=b[y,345:368,:3].mean(1)
   xs=np.where(l-r>30)[0]+345
   print(y,'post_strong_darker_pixels',xs.tolist(),'center_before',float(l[7:16].mean()),'center_after',float(r[7:16].mean()))
   assert xs.tolist()==list(range(351,362))
 if v=='top':
  assert np.array_equal(a[:,:,3],b[:,:,3]) and c.sum()<=1 and rgb.max()<=2
print('PASS bounded visual comparison')
