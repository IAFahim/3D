import json,numpy as np
from PIL import Image
from pathlib import Path
p=Path(__file__).parent
targets=json.load(open(p/'native/targets.json'));scale=960/8.2;out={}
for view in ['west-gable','east-gable','overview']:
 a=np.array(Image.open(p/('original-'+view+'.png')));b=np.array(Image.open(p/('candidate-'+view+'.png')));d=np.max(np.abs(a[:,:,:3].astype('int16')-b[:,:,:3]),axis=2)
 o={'alpha_exact':bool(np.array_equal(a[:,:,3],b[:,:,3])),'shape':list(a.shape),'rgb_exact_count':int(np.count_nonzero(d==0)),'total':int(d.size)}
 for threshold in [8,20,40]:
  y,x=np.where(d>threshold);o['diff_gt_'+str(threshold)]={'count':int(len(x)),'bounds_xyxy_inclusive':[int(x.min()),int(y.min()),int(x.max()),int(y.max())] if len(x) else None}
 if view.endswith('gable'):
  side=view.split('-')[0];sign=1 if side=='west' else -1;slits=[];vents=[]
  for q in targets:
   if q['west']!=(side=='west'):continue
   samples=[(q['lo']+q['hi'])/2] if q['vent'] else [q['lo']+.02,(q['lo']+q['hi'])/2,q['hi']-.02]
   for z in samples:
    roof=4.92+.9*(z+3.6)/3.92 if z<-3.6 else 4.92-.9*(z+3.6)/3.89
    y=4.35 if q['vent'] else (roof+q['top'])/2
    xp=int(np.floor(480+sign*(z+3.6)*scale));yp=int(np.floor(160-(y-4.42)*scale));old=a[yp,xp,:3].astype(int);new=b[yp,xp,:3].astype(int)
    item={'id':q['id'],'pixel_xy':[xp,yp],'world_z_y':[z,y],'original_rgb':old.tolist(),'candidate_rgb':new.tolist(),'max_channel_diff':int(np.max(np.abs(old-new)))}
    (vents if q['vent'] else slits).append(item)
  o['projected_samples']={'slits':slits,'vents':vents,'original_neutral_slits_RGB_range_lte8':sum(max(q['original_rgb'])-min(q['original_rgb'])<=8 for q in slits),'candidate_neutral_slits_RGB_range_lte8':sum(max(q['candidate_rgb'])-min(q['candidate_rgb'])<=8 for q in slits),'exact_unchanged_vent_pixels':sum(q['original_rgb']==q['candidate_rgb'] for q in vents)}
  assert len(slits)==90 and len(vents)==4
  assert o['projected_samples']['original_neutral_slits_RGB_range_lte8']==90 and o['projected_samples']['candidate_neutral_slits_RGB_range_lte8']==0 and o['projected_samples']['exact_unchanged_vent_pixels']==4
  o['above_roof_y_0_78']={'max_diff':int(d[:78].max()),'rgb_exact':int(np.count_nonzero(d[:78]==0)),'count':int(d[:78].size)}
  o['below_gable_y_208_320']={'max_diff':int(d[208:].max()),'mean_max_diff':float(d[208:].mean()),'gt20':int(np.count_nonzero(d[208:]>20)),'count':int(d[208:].size)}
 out[view]=o
(p/'visual-comparison.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
for k,v in out.items():
 print(k,{a:b for a,b in v.items() if a!='projected_samples'},'samples',({a:b for a,b in v['projected_samples'].items() if a not in ['slits','vents']} if 'projected_samples' in v else None))
