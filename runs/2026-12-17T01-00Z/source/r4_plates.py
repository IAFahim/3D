"""Register genuinely generated side/plan plates. One positive similarity scale+translation per raw; no local warp."""
import hashlib,json
from pathlib import Path
import numpy as np
from PIL import Image
from mesh import BASE
from verify import pair
R=BASE/'reference';B=BASE/'benchmark';V=BASE/'render'
digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def output(path,obj):path.write_text(json.dumps(obj,indent=2)+'\n')
def spans(row):return np.flatnonzero(np.diff(np.r_[0,row,0])).reshape(-1,2).tolist()
def mask(im):return np.asarray(im)[:,:,3]>=128
def side(im):
 m=mask(im);y,x=np.nonzero(m)
 a=np.where(m[:,240])[0]
 points=spans(m[430])
 steps=[spans(m[h])[0][0] if len(spans(m[h])) else None for h in [596,588,577]]
 strips=[spans(m[:,i]) for i in [236,240,244]]
 return dict(alpha128BoundsXYXY=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)],
      apexTopRow=int(y.min()),postAndWallIntervalsAt430=points,
      postPixelsAt430=sum(b-a for a,b in points[:-1]),
      bayVerticalIntervals=strips,frontStepTip=int(x.min()),leftmostAtRows596_588_577=steps)
def roof(im):
 m=mask(im);y,x=np.nonzero(m);t=np.where(m[:,420])[0]
 return dict(alpha128BoundsXYXY=[int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)],
       stairExtentBottomExclusive=int(t.max()+1),centerlineRGB665toEnd=np.asarray(im)[665:t.max()+1,420,:3].tolist())
def apply(src,key,s,source,dst,sha):
 assert digest(R/src)==sha
 im=Image.open(R/src);assert im.mode=='RGBA' and im.size==(1254,1254) and im.getchannel('A').getextrema()[0]==0
 tx,ty=(v-s*u for u,v in zip(source,dst)); iv=(1/s,0,-tx/s,0,1/s,-ty/s)
 a=np.array(im.convert('RGBa').transform((840,840),Image.Transform.AFFINE,iv,
     resample=Image.Resampling.BICUBIC,fillcolor=(0,0,0,0)).convert('RGBA'))
 a[a[:,:,3]<=6]=0
 p=Image.fromarray(a);assert p.getchannel('A').getextrema()[0]==0 and p.getchannel('A').getextrema()[1]>=250
 note=dict(source=src,source_sha256=sha,dimensions=im.size,projection=key,scale=s,
      singleUniformInputToOutputAffine=[s,0,tx,0,s,ty],output_to_source_affine=iv,
      transparentPixels=int((a[:,:,3]==0).sum()))
 return p,note
def main():
 old=json.loads((R/'round-3-registration.json').read_text())
 report=dict(method='Generated illustrations only. One global uniform scale and translation per input, bicubic premultiplied alpha, discard alpha 0–6 only. Front taken verbatim from Round 3. No local stretching, redrawing or model render used as a reference.',
   coordinateSystem='840 by 840, 12.6 m orthographic, 66.6667 pixels per metre, same elevation datum and plan origin. See cameras.json.',
   scope='This is a replacement source set. The pre-interruption R4 side image was not recovered. No previous measurement of that lost image is reused.',
   publishedRound3='https://github.com/IAFahim/3D/tree/804852537fe92045980ee247809788860b87161e/runs/2026-12-17T01-00Z',
   front=next(i for i in old['images'] if i['name']=='front'))
 assert digest(R/'front.png')==report['front']['output_sha256']
 plateOptions={
  'right':('raw-right-r4-a.png',[
    ('raw-right-r4-a.png',.652,(627,943),(420,607),'7fb14ac56830790ea2305db9db3020de97b44bd359b602dec3c0a4d895f96161'),
    ('raw-right-r4-b.png',.652,(626,942),(420,607),'db4e121ada3b4452e3bf6f00d343d77230aa54ac4fe398bb2cba6c771d0a35f6'),
    ('raw-right-r4-c.png',.652,(627,943),(420,607),'22208260eb1898859ea7b44f0d728a56313222207ecfa0eac742c088c756c560')],
    'right-r3-original.png',side),
  'top':('raw-top-r4.png',[
    ('raw-top-r4.png',.674,(627,626),(420,420),'bd403c305736e2cfe5df2d0de00c0713f2e07c93fcf0ebe9513386dcd9f65142')],
    'top-r3-original.png',roof)}
 for key,(selected,choices,original,profile) in plateOptions.items():
  actual=Image.open(V/(key+'.png')).convert('RGBA')
  check={'observedGLB':profile(actual),'render_sha256':digest(V/(key+'.png'))}
  past=Image.open(R/original).convert('RGBA')
  check.update(round3=dict(measured=profile(past),comparison=pair(past,actual),sha256=digest(R/original)))
  for row in choices:
   f,note=apply(row[0],key,*row[1:])
   check[row[0]]=dict(**note,measured=profile(f),comparison=pair(f,actual))
   if row[0]==selected:
    dest=R/(key+'.png')
    f.save(dest,optimize=True)
    report[key]=dict(**note,output_sha256=digest(dest),path='reference/'+key+'.png')
  assert key in report
  check['selected']=selected;output(B/(key+'-reference-candidates.json'),check)
 output(R/'registration.json',report)
 patches={}
 for name,box in [('front',(320,286,525,356)),('right',(322,306,525,355)),('top',(274,229,568,308))]:
  stats={'boxXYXY':box}
  for source in [R,V]:
   ar=np.asarray(Image.open(source/(name+'.png')).crop(box)).astype(float)
   assert ar[:,:,3].min()>=210
   rgb=ar[:,:,:3];stats[source.name]=dict(meanSRGB=rgb.mean((0,1)).round(3).tolist(),stdSRGB=rgb.std((0,1)).round(3).tolist())
  patches[name]=stats
 output(B/'roof-color.json',patches)
if __name__=='__main__':main()

