"""Apply only the verified transparent overhead edit; preserve untouched raw and R4 source."""
from pathlib import Path
import json
import numpy as np
from PIL import Image
from r4_plates import apply,pair,digest,R,BASE,roof
def shap(im):
 m=np.asarray(im)[:,:,3]>=128
 w=np.where(m[711])[0]
 return dict(widthAtY712=int(w.size),extentsAtY712=[int(w.min()),int(w.max())],
             lipBottom=int(np.where(m[:,420])[0].max()),alphaBounds=roof(im)['alpha128BoundsXYXY'])
def main():
 src=R/'raw-top-r5.png'
 dst=R/'top.png'
 generated,info=apply(src.name,'top',.674,(627,626),(420,420),'f7e1a6a29d2a58e96c56f90df42e899519a547488539ec794e5a3ee33f89af69')
 prior,_=apply('raw-top-r4.png','top',.674,(627,626),(420,420),'bd403c305736e2cfe5df2d0de00c0713f2e07c93fcf0ebe9513386dcd9f65142')
 actual=Image.open(BASE/'render'/'top.png').convert('RGBA')
 before,after,target=(shap(k) for k in (prior,generated,actual))
 assert abs(after['widthAtY712']-target['widthAtY712'])<abs(before['widthAtY712']-target['widthAtY712'])
 assert abs(after['lipBottom']-target['lipBottom'])<abs(before['lipBottom']-target['lipBottom'])
 baseline=pair(prior,actual);delta=pair(generated,actual)
 assert delta['iou']>baseline['iou']-.01
 generated.save(dst,optimize=True)
 report=dict(method='Genuinely generated transparent overhead edit applied via unchanged global uniform scale and translation. No model-render inputs, mesh layers, local warps or manual pixels.',
             previous=before,current=after,model=target,previousAgreement=baseline,currentAgreement=delta,selected=info,
             outputSHA256=digest(dst),rightAlternativeRejected=dict(
                sourceSHA256='dc13cbb9395bc6c331a6df6dd2012ff744fb1e6d343114420080f290f05ba070',
                reason='Focused imagegen edit overshot required 31-px roof correction by roughly 39 raw px and introduced a fourth stair rise. Kept verified R4 side.'))
 (BASE/'benchmark'/'r5-reference-selection.json').write_text(json.dumps(report,indent=2)+'\n')
 path=R/'registration.json';prior=json.loads(path.read_text())
 prior['topR4']=prior['top'] if 'topR4' not in prior else prior['topR4']
 prior['top']=dict(info,output_sha256=digest(dst),path='reference/top.png')
 prior['scope']='Original front, R4 genuine replacement side (missing before R4 recovery), and R5 genuine overhead refinement. No earlier measurements of the lost side are reused.'
 path.write_text(json.dumps(prior,indent=2)+'\n')
 print(json.dumps(report,indent=2))
if __name__=='__main__':main()

