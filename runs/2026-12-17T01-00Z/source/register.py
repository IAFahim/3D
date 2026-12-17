"""Build transparent design plates via one uniform scale+translation per source panel."""
from pathlib import Path
import argparse,hashlib,json,shutil
from PIL import Image
import numpy as np
from build import EX,EY,EH,RH,RIDGE,STAIR_FRONT,PLINTH_FRONT,F,YF,YB,X,RETURN_Z
from mesh import BASE

PIX=840/12.6
x=lambda v:420+v*PIX
y=lambda z:420+(2.8-z)*PIX
top=lambda v:420-v*PIX
EAVE=y(EH)
APEX=y(RH+.035)
FLOOR=y(F)
GRADE=y(0.)
STEPS=top(STAIR_FRONT)

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('image',type=Path)
 parser.add_argument('--right-elevation',type=Path,default=None)
 args=parser.parse_args()
 q=args.image.read_bytes()
 raw=Image.open(args.image).convert('RGBA')
 assert raw.size==(2172,724)
 path=BASE/'reference'
 path.mkdir(exist_ok=True)
 source=path/'raw-triptych.png'
 if args.image.resolve()!=source.resolve():source.write_bytes(q)
 assert source.read_bytes()==q
 originalhash=hashlib.sha256(q).hexdigest()
 plan={}
 front=[
  ('eave-left',(18.4,373.2),(x(-EX),EAVE),3.),
  ('eave-right',(707.5,373.2),(x(EX),EAVE),3.),
  ('ridge-left',(275.,205.),(x(-RIDGE),APEX),1.5),
  ('ridge-right',(449.,205.),(x(RIDGE),APEX),1.5),
  ('plinth-left-ground',(41.,611.5),(x(-4.63),GRADE),1.6),
  ('plinth-right-ground',(687.5,611.5),(x(4.63),GRADE),1.6),
  ('left-wall-outer',(52,468),(x(-X),None),1.4),
  ('right-wall-outer',(676,468),(x(X),None),1.4),
  ('plinth-top-center',(363.,568.),(420,FLOOR),.7),
  ('stair-bottom-center',(363.5,620.),(420,GRADE),1.),
 ]
 for u,h in zip((129.5,244.,486.,600.),(-3.36,-1.71,1.71,3.36)):
  front += [('shutter-head-%g'%h,(u,413.),(x(h),y(2.79)),.6),
            ('shutter-sill-%g'%h,(u,498.),(x(h),y(1.59)),.6)]
 plan['front']=((362.95,373.2),(420.,EAVE),front)
 right=[
  ('eave-front',(97.5,373.2),(x(-EY),EAVE),3.),
  ('eave-back',(663.5,373.2),(x(EY),EAVE),3.),
  ('roof-apex',(385.,203.),(420.,APEX),2.5),
  ('rear-ground',(645,611.5),(x(3.72),GRADE),1.7),
  ('front-wall',(227.,463.),(x(YF),None),1.4),
  ('back-wall',(633.,463.),(x(YB),None),1.4),
  ('post-front',(139.5,481),(x(-3.47),None),1.1),
  ('post-return',(159,481),(x(-3.195),None),1.1),
  ('first-tread-nose',(60,596),(x(STAIR_FRONT),y(.16)),.9),
  ('middle-tread-nose',(78.,580),(x(STAIR_FRONT+.30),y(.32)),.7),
  ('upper-tread-nose',(91.5,566),(x(STAIR_FRONT+.60),FLOOR),.7),
  ('stair-bottom',(63,611.5),(x(STAIR_FRONT),GRADE),.9)
 ]
 for u,h in zip((331.5,534.),(-.65,2.28)):
  right += [('shutter-head-%g'%h,(u,413.),(x(h),y(2.79)),.8),
            ('shutter-sill-%g'%h,(u,499.),(x(h),y(1.59)),.8)]
 plan['right']=((380.5,373.2),(420.,EAVE),right)
 plan['top']=((369.8,366.3),(420.,420.),[
  ('roof-left-mid',(62.5,367.),(x(-EX),None),3.2),
  ('roof-right-mid',(677.5,367.),(x(EX),None),3.2),
  ('roof-back-mid',(369.,119.5),(None,top(EY)),3.2),
  ('roof-front-mid',(302.,613.5),(None,top(-EY)),3.2),
  ('ridge-joint-left',(308.,367.),(x(-RIDGE),420.),1.2),
  ('ridge-joint-right',(431.,367.),(x(RIDGE),420.),1.2),
  ('stair-end-mid',(369.,658.),(420.,STEPS),.7),
  ('stair-end-left',(321.,657.),(x(-.73),STEPS),.55),
  ('stair-end-right',(417.,657.),(x(.73),STEPS),.55),
 ])
 right_alt=None
 if args.right_elevation:
  no_perspective=args.right_elevation.read_bytes()
  rpath=path/'raw-right-r3.png'
  if args.right_elevation.resolve()!=rpath.resolve():rpath.write_bytes(no_perspective)
  r=Image.open(rpath).convert('RGBA')
  assert r.size==(1254,1254) and r.getchannel('A').getextrema()==(0,255)
  right_alt=(r,rpath,hashlib.sha256(no_perspective).hexdigest())
  right=[
   ('eave-front',(135.,604.),(x(-EY),EAVE),2.4),
   ('eave-back',(1181.,604.),(x(EY),EAVE),2.4),
   ('roof-apex',(667.,260.),(420.,APEX),3.4),
   ('rear-ground',(1158.,1062.),(x(3.72),GRADE),1.5),
   ('front-wall',(377.,737.),(x(YF),None),1.8),
   ('back-wall',(1132.,737.),(x(YB),None),1.8),
   ('post-front',(199.,735.),(x(-3.47),None),1.1),
   ('post-return',(233.5,735.),(x(-3.195),None),1.1),
   ('side-header-underside',(293.,655.),(None,y(RETURN_Z)),1.1),
   ('deck-surface',(293.,968.),(None,FLOOR),1.5),
   ('first-tread-nose',(77.5,1029.),(x(STAIR_FRONT),y(.16)),.65),
   ('middle-tread-nose',(114.,998.),(x(STAIR_FRONT+.30),y(.32)),.65),
   ('upper-tread-nose',(152.,969.),(x(STAIR_FRONT+.60),FLOOR),.65),
   ('stair-bottom',(77.5,1062.),(x(STAIR_FRONT),GRADE),.7)]
  for u,v in ((571.,-.65),(949.,2.28)):
   right.extend((('shutter-head-%g'%v,(u,682.),(x(v),y(2.79)),.65),
                 ('shutter-sill-%g'%v,(u,846.),(x(v),y(1.59)),.65)))
  plan['right']=((658.5,604.),(420.,EAVE),right)
 results=[]
 for i,(name,(src,dst,rows)) in enumerate(plan.items()):
  nom=np.zeros(2);denom=np.zeros(2)
  for n,v,w,weight in rows:
   for j in range(2):
    if w[j] is not None:
     nom[j]+=weight*(v[j]-src[j])*(w[j]-dst[j])
     denom[j]+=weight*(v[j]-src[j])**2
  scale=float(nom.sum()/denom.sum())
  offset=[float(dst[j]-scale*src[j]) for j in range(2)]
  forward=[scale,0.,offset[0],0.,scale,offset[1]]
  inverse=[1./scale,0.,-offset[0]/scale,0.,1./scale,-offset[1]/scale]
  picture,picturepath,sourcehash=raw,source,originalhash
  crop=[i*724,0,(i+1)*724,724]
  if name=='right' and right_alt:
   picture,picturepath,sourcehash=right_alt
   crop=[0,0,*picture.size]
  a=picture.crop(crop).convert('RGBa').transform((840,840),Image.Transform.AFFINE,inverse,resample=Image.Resampling.BICUBIC,fillcolor=(0,0,0,0)).convert('RGBA')
  data=np.asarray(a).copy()
  data[data[:,:,3]<=6]=0
  m=Image.fromarray(data);file=path/(name+'.png');m.save(file,optimize=True)
  marks=[];err=[];step=[];roof=[]
  for n,v,w,weight in rows:
   track=[round(scale*v[j]+offset[j],4) for j in range(2)]
   r=[None if w[j] is None else round(track[j]-w[j],4) for j in range(2)]
   err.extend(j for j in r if j is not None)
   if n.startswith(('stair','first-tread','middle-tread','upper-tread')):step.extend(j for j in r if j is not None)
   if n.startswith(('eave','ridge','roof')):roof.extend(j for j in r if j is not None)
   marks.append(dict(name=n,originalCroppedPixels=v,registeredPixels=track,modelProjectionPixels=w,residualPixels=r,fitWeight=weight))
  summary=dict(name=name,path='reference/'+file.name,source=picturepath.name,source_sha256=sourcehash,
    sourceCropXYXY=crop,scale=scale,singleUniformInputToOutputAffine=forward,output_to_source_affine=inverse,
    output_sha256=hashlib.sha256(file.read_bytes()).hexdigest(),fullyTransparent=int(np.count_nonzero(data[:,:,3]==0)),
    alpha128bbox=list(m.getchannel('A').point(lambda a:255 if a>=128 else 0).getbbox()),
    rmsLandmarkPixels=round(float(np.sqrt(np.mean(np.square(err)))),3),
    roofRMSPixels=round(float(np.sqrt(np.mean(np.square(roof)))),3),
    stairRMSPixels=round(float(np.sqrt(np.mean(np.square(step)))),3),
    anchors=marks)
  results.append(summary)
  print(name,scale,summary['alpha128bbox'],'rms roof/stairs/all',summary['roofRMSPixels'],summary['stairRMSPixels'],summary['rmsLandmarkPixels'],flush=True)
  for row in marks:
   if row['name'] in ('first-tread-nose','stair-end-mid','roof-front-mid','roof-apex','ridge-left','ridge-right','eave-front','eave-left','plinth-top-center'):
    print(row['name'],row['registeredPixels'],'vs',row['modelProjectionPixels'],'delta',row['residualPixels'])
 ans=dict(method='Independent square crops of an unwarped original. One uniform isotropic scale and translation per view; no stretching, local image manipulation, or repaint. Bicubic premultiplied-alpha resampling, remove 0–6 incidental fringe alpha.',
  sourceSource='Independent generated Sylhet design triptych with slate-palette and center-pipe-removal edits; no model renders served as source images.',
  target='12.60m orthographic on 840×840, 66.6667 px/m. Shared eave row front/right and center axis; all residuals retained.',
  rawDimensions=[2172,724],source_sha256=originalhash,images=results)
 if right_alt:
  ans['sourceSource']+=' Round 3 uses an independently generated true right elevation; the earlier source plate and independently registered side are preserved unchanged.'
  ans['replacementRight']=dict(source=right_alt[1].name,dimensions=right_alt[0].size,source_sha256=right_alt[2],
     oldRegistration='round-2-registration.json',oldSideImage='right-r2-original.png')
 (path/'registration.json').write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()

