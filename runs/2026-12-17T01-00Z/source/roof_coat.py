"""A zinc finish on existing roof skin vertices. Original atlas pixels/UVs stay fixed."""
import numpy as np
from mesh import linear

# World face order: front, right, rear, left. The replacement right plate is
# already close in average value; only a cooler blue bias is needed there.
BIAS=((1.,.975,1.),(1.005,1.006,1.082),(1.09,1.03,.992),(1.,1.,1.012))
RIB_AMPLITUDE=(13.6,8.2,14.0,10.0)
RIB_PITCH=(.108,.090,.118,.104)
RIB_PAL=(34,112)

def rib_count(width,side):
    return round(2.*width/RIB_PITCH[side])
BAND_KEEP=(.49,.44,.55,.48)

def srgb(c):
    c=np.maximum(c,0.)
    return 255.*np.where(c<=.0031308,12.92*c,1.055*c**(1./2.4)-.055)

def zinc(mesh, face_indices, side, lod, width, eh, rh):
    assert lod in (0,1)
    ids,inv=np.unique(np.asarray(face_indices,int),return_inverse=True)
    assert len(ids)>0 and len(inv)%3==0
    pos=np.array([mesh.pos[k] for k in ids])
    uv=np.array([mesh.uv[k] for k in ids])
    cs=np.array([mesh.colors[k] for k in ids])
    assert (cs[:,3]==255).all()
    px,py=np.floor(uv.T*128).astype(int)
    swatch=linear(mesh.base[py,px])
    base=srgb(swatch*cs[:,:3]/255.*np.asarray(BIAS[side]))
    cap=np.where(cs[:,:3]==255,255,254)
    maxrgb=srgb(swatch*cap/255.)
    tri=pos[inv].reshape(-1,3,3)
    area=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)*.5
    weight=np.bincount(inv,weights=np.repeat(area/3.,3),minlength=len(ids))
    mean=lambda a:weight@a/weight.sum()
    color=base
    if lod==0:
        along=pos[:,0] if side%2==0 else -pos[:,2]
        n=rib_count(width,side)
        phase=((along+width)*n/(2.*width))%1.
        peak=1.-4.*abs(phase-.5)
        slope=np.clip((pos[:,1]-eh)/(rh-eh),0.,1.)
        weather=.72+.28*np.cos(2.*np.pi*(.47*slope+.22*np.sin(along*.89)) )**2
        coherence=.17*np.sin(2.*np.pi*(along/.97+.29*slope))
        tint=RIB_AMPLITUDE[side]*(peak*weather+coherence)
        color=mean(base)+(base-mean(base))*BAND_KEEP[side]+(tint-mean(tint))[:,None]
        palx,paly=RIB_PAL
        swatch=np.broadcast_to(linear(mesh.base[paly,palx]),swatch.shape)
        cap=np.full_like(cap,248)
        maxrgb=srgb(swatch*cap/255.)
        target=np.minimum(mean(base)+np.array([-1.1,.4,1.3]),mean(maxrgb)-.003)-(.8 if side==2 else 0.)
        lo,hi=np.full(3,-32.),np.full(3,32.)
        for _ in range(16):
            shift=(lo+hi)*.5
            lower=mean(np.clip(color+shift,0.,maxrgb))<target
            lo=np.where(lower,shift,lo)
            hi=np.where(lower,hi,shift)
        color=color+(lo+hi)*.5
    wanted=linear(np.clip(color,0.,maxrgb))
    value=np.minimum(cap,np.rint(255.*wanted/np.maximum(swatch,1.e-8))).astype(int)
    assert ((value>=0)&(value<=cap)).all()
    for k,row in zip(ids,value):
        mesh.colors[k]=(*row,255)
        if lod==0:mesh.uv[k]=((palx+.5)/128,(paly+.5)/128)
    return set(int(k) for k in ids)

