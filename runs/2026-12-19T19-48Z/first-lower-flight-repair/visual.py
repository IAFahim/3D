from PIL import Image,ImageDraw
import numpy as np
a=Image.open('base-detail.png').convert('RGBA');b=Image.open('candidate-detail.png').convert('RGBA')
A=np.asarray(a,dtype=np.int16);B=np.asarray(b,dtype=np.int16)
d=np.max(abs(B[:,:,:3]-A[:,:,:3]),axis=2)
m=Image.new('1',a.size);ImageDraw.Draw(m).polygon([(225,142),(287,181),(256,220),(195,181)],fill=1)
R=np.asarray(m,dtype=bool);lum=lambda v:np.dot(v[:,:,:3],[.2126,.7152,.0722]);LA,LB=lum(A),lum(B)
print('ROI pixels',R.sum(),'base median luma',np.median(LA[R]),'candidate median',np.median(LB[R]),'pixels +60',np.count_nonzero((LB-LA>60)&R),'base <110',np.count_nonzero((LA<110)&R),'candidate <110',np.count_nonzero((LB<110)&R))
print('full alpha exact',np.array_equal(A[:,:,3],B[:,:,3]),'full maxchannel>60',np.count_nonzero(d>60))
assert np.array_equal(A[:,:,3],B[:,:,3])
for name,img in [('base',a),('candidate',b)]:
 p=name+'-detail-clean.png';img.save(p)
 assert np.array_equal(np.asarray(Image.open(p).convert('RGBA')),np.asarray(img))
 assert not Image.open(p).info
 print(p,'decoded RGBA byte identical; metadata absent')
