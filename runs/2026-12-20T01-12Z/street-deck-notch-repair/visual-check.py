from PIL import Image
from pathlib import Path
import numpy as np,json
p=Path(__file__).parent;output={}
for view,roi in [('notch-full',(153,125,331,235)),('notch-isolated',(0,15,337,235)),('notch-wide',(187,73,469,408))]:
 a=np.array(Image.open(p/('original-'+view+'.png')));b=np.array(Image.open(p/('candidate-'+view+'.png')))
 assert a.shape==b.shape and a.shape[2]==4
 am=a[:,:,:3].max(2);bm=b[:,:,:3].max(2);diff=np.max(np.abs(a[:,:,:3].astype('int16')-b[:,:,:3]),axis=2)
 x0,y0,x1,y1=roi;m=np.zeros(diff.shape,bool);m[y0:y1,x0:x1]=True
 dark=m&(am<=8);assert dark.any()
 recovered=dark&(bm>50)
 info={'shape':list(a.shape),'alpha_exact':bool(np.array_equal(a[:,:,3],b[:,:,3])),'roi_xyxy_exclusive':list(roi),'baseline_black_le8':int(dark.sum()),'candidate_black_le8_in_same_pixels':int((dark&(bm<=8)).sum()),'recovered_gt50':int(recovered.sum()),'candidate_mean_rgb_at_old_black':b[:,:,:3][dark].mean(0).tolist(),'roi_rgb_diff_gt20':int((m&(diff>20)).sum()),'outside_rgb_diff_gt20':int((~m&(diff>20)).sum()),'outside_rgb_diff_gt8':int((~m&(diff>8)).sum()),'outside_max_diff':int(diff[~m].max())}
 if view=='notch-full':
  other=np.zeros(diff.shape,bool);other[160:218,340:480]=True;otherdark=other&(am<=8)
  info['unrelated_black_patch_baseline_pixels']=int(otherdark.sum());info['unrelated_black_patch_still_black']=int((otherdark&(bm<=8)).sum())
 assert info['alpha_exact'] and info['recovered_gt50']==info['baseline_black_le8'] and info['candidate_black_le8_in_same_pixels']==0
 output[view]=info
Path('visual-comparison.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n')
print(json.dumps(output,indent=2,sort_keys=True))
