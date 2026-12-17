"""Cull buried faces at solid-to-solid contacts. Keep boundaries between moving parts intact."""
import numpy as np
def compact(mesh,leaves):
    m=mesh
    p=np.asarray(m.pos)
    f=np.asarray(m.indices).reshape(-1,3)
    pts=p[f]
    normals=np.asarray(m.norm)[f[:,0]]
    labels=np.array([name for (name,start),(_,end) in zip(m.parts,m.parts[1:]+[['',f.size]]) for _ in range((end-start)//3)])
    keep=np.ones(len(f),bool)
    cells={}
    # Every eligible contact patch consists of consecutive axis-aligned quad tris.
    for i in range(0,len(f),2):
        if labels[i] in leaves or labels[i]!=labels[i+1]:continue
        n=normals[i]
        if np.abs(n).max()!=1:continue
        axis=np.abs(n).argmax()
        quad=pts[i:i+2].reshape(-1,3)
        p0,p1=np.round(quad.min(0),6),np.round(quad.max(0),6)
        if p0[axis]!=p1[axis]:continue
        if np.any((np.round(quad,6)!=p0)&(np.round(quad,6)!=p1)):continue
        ax,bx=[j for j in range(3) if j!=axis]
        cells.setdefault((axis,p0[axis]),[]).append((i,n[axis],p0[ax],p1[ax],p0[bx],p1[bx]))
    for cell in cells.values():
        a=np.array(cell)
        for i,s,x,X,y,Y in cell:
            width=np.maximum(0,np.minimum(X,a[:,3])-np.maximum(x,a[:,2]))
            height=np.maximum(0,np.minimum(Y,a[:,5])-np.maximum(y,a[:,4]))
            covered=np.sum((a[:,1]*s<0)*width*height)
            # Contacts are independently checked to have no positive same-face overlap.
            if abs(covered-(X-x)*(Y-y))<1.e-11:keep[i:i+2]=False
    prefix=np.r_[0,np.cumsum(keep)]
    m.parts=[[name,int(prefix[idx//3]*3)] for name,idx in m.parts]
    f=f[keep]
    used,index=np.unique(f.reshape(-1),return_inverse=True)
    m.indices=index.reshape(-1).tolist()
    for key in ['pos','norm','uv','colors']:
        attr=getattr(m,key)
        setattr(m,key,[attr[i] for i in used])
