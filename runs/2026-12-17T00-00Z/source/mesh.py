"""Small indexed flat-shaded mesh authoring kit. Coordinates: X right, Y inland, Z up."""
import hashlib, io, json, struct
from pathlib import Path
import numpy as np
from PIL import Image
from masonry import pack

BASE=Path(__file__).resolve().parents[1]
MAPS={
    'BaseColor':'ddf191b01d541ccde7fafeac9e9865e75543b5cfa9cff0b82453fa45d23aeea5',
    'Emission':'088aa152d78a1536953812ebf8e9c3a2bef8dd4a8ec24057c25f9fa2d1df7165',
    'Attributes':'30474f4b497a7bcc5f2315b432ae172ed4a714c264b6196a81b78fdb9bcefad9'}
def maps():
    raw={}
    for n,digest in MAPS.items():
        data=(BASE.parents[1]/('ImphenziaPixPal_'+n+'.png')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==digest, n
        raw[n]=data
    a=np.asarray(Image.open(io.BytesIO(raw['Attributes'])))
    # PixPal R = metal, G = smoothness. B selects scrolling, not a PBR channel.
    # Floor roughness to keep the finish of galvanized metal soft, not a mirror.
    orm=np.empty((128,128,3),np.uint8)
    orm[:,:,0]=255
    orm[:,:,1]=np.clip(217-0.31*a[:,:,1],64,217)
    orm[:,:,2]=np.rint(0.36*a[:,:,0])
    packed=io.BytesIO()
    Image.fromarray(orm).save(packed,format='PNG')
    raw['ORM']=packed.getvalue()
    return raw

def linear(col):
    s=np.asarray(col)/255.
    return np.where(s<=0.04045,s/12.92,((s+0.055)/1.055)**2.4)

class Mesh:
    def __init__(self):
        self.pos=[]; self.norm=[]; self.uv=[]; self.colors=[]; self.indices=[]
        self.parts=[]; raw=maps(); self.tex=pack(raw); self.cache={}
        self.base=np.asarray(Image.open(io.BytesIO(raw['BaseColor'])))[:,:,:3]
        self.paint={}
    def part(self,name):
        self.parts.append([name,len(self.indices)])
        self.cache.clear()
    def tint(self,key,rgb,metal=False):
        # Pick a single nearest physical ink texel, apply a subtle linear color grade.
        want=np.array(list(bytes.fromhex(rgb)))
        if metal:
            target=self.base[103:127,27:51].copy()
            dx,dy=27,103
        else:
            target=self.base[63:95,16:48].copy()
            dx,dy=16,63
        gap=target.astype(float)-want
        score=np.sum(np.where(gap<0,gap*gap*25,gap*gap),axis=2)
        j,i=np.unravel_index(score.argmin(),score.shape)
        sample=self.base[j+dy,i+dx]
        self.paint[key]=(int(i+dx),int(j+dy),tuple(np.rint(255*np.minimum(1.,linear(want)/np.maximum(1e-5,linear(sample)))).astype(int)))
    def face(self,points,m):
        p=np.asarray(points,float)
        n=np.cross(p[1]-p[0],p[2]-p[0])
        length=np.linalg.norm(n)
        assert length>1e-10,(points,m)
        n/=length
        assert np.max(np.abs((p-p[0])@n))<1e-5,(m,points)
        x,y,tint=self.paint[m]
        uv=((x+.5)/512,(y+.5)/512)
        bond=m=="brick" and abs(n[2])<1.e-5
        vi=[]
        for v in p:
            # Right-handed Blender XYZ -> glTF X,Y,-Z axis conversion.
            if bond:
                run=v[0]+3 if abs(n[1])>.65 else v[1]+5
                uv=((8+48*run)/512,(504-48*v[2])/512)
                tint=(255,255,255)
                assert .001<uv[0]<.999 and .26<uv[1]<.999
            k=(tuple(np.round(v,6)),tuple(np.round(n,6)),m)
            idx=self.cache.get(k)
            if idx is None:
                idx=len(self.pos); self.cache[k]=idx
                self.pos.append((v[0],v[2],-v[1]))
                self.norm.append((n[0],n[2],-n[1]))
                self.uv.append(uv);self.colors.append((*tint,255))
            vi.append(idx)
        for i in range(1,len(p)-1):
            self.indices.extend((vi[0],vi[i],vi[i+1]))
    def prism(self,poly,offset,m,edge_ink=None,omit_sides=()):
        p=np.array(poly,float); off=np.array(offset,float)
        if np.dot(np.cross(p[1]-p[0],p[2]-p[0]),off)<0:p=p[::-1]
        q=p+off
        self.face(p[::-1],m); self.face(q,m)
        for i in range(len(p)):
            if i in omit_sides:continue
            j=(i+1)%len(p)
            self.face([p[i],p[j],q[j],q[i]],edge_ink.get(i,m) if edge_ink else m)
    def box(self,x0,x1,y0,y1,z0,z1,m):
        assert x1>x0 and y1>y0 and z1>z0,(x0,x1,y0,y1,z0,z1,m)
        self.prism([(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0)],(0,0,z1-z0),m)
    def beam(self,a,b,w,h,m,across=None):
        a=np.asarray(a,float);b=np.asarray(b,float);d=b-a;d/=np.linalg.norm(d)
        if across is None:across=[0,0,1] if abs(d[2])<.999 else [0,1,0]
        u=np.cross(d,across);u*=w/(2*np.linalg.norm(u));v=np.cross(d,u);v*=h/(2*np.linalg.norm(v))
        self.prism([a+u+v,a-u+v,a-u-v,a+u-v],b-a,m)
    def write(self,name):
        blob=bytearray()
        doc={'asset':{'version':'2.0','generator':'Conch Court / 3D Workshop'},'scene':0,
             'scenes':[{'nodes':[0]}],'nodes':[{'mesh':0,'name':name}],'meshes':[],
             'buffers':[],'bufferViews':[],'accessors':[]}
        def view(data,target=None):
            blob.extend(bytes((-len(blob))%4))
            obj={'buffer':0,'byteOffset':len(blob),'byteLength':len(data)}
            if target is not None:obj['target']=target
            doc['bufferViews'].append(obj);blob.extend(data)
            return len(doc['bufferViews'])-1
        def acc(data,t,ty,normal=False):
            arr=np.array(data,dtype=t)
            a={'bufferView':view(arr.tobytes(),34963 if ty=='SCALAR' else 34962),
               'componentType':{'<f4':5126,'<u2':5123,'<u4':5125,'u1':5121}[t],
               'count':len(arr),'type':ty}
            if normal:a['normalized']=True
            if data is self.pos:a.update(min=arr.min(0).tolist(),max=arr.max(0).tolist())
            doc['accessors'].append(a)
            return len(doc['accessors'])-1
        attrs={'POSITION':acc(self.pos,'<f4','VEC3'),'NORMAL':acc(self.norm,'<f4','VEC3')}
        if name!='collision':
            attrs.update(TEXCOORD_0=acc(self.uv,'<f4','VEC2'),COLOR_0=acc(self.colors,'u1','VEC4',True))
        prim={'attributes':attrs,'indices':acc(self.indices,'<u2' if len(self.pos)<65535 else '<u4','SCALAR'),'mode':4}
        doc['meshes']=[{'name':name,'primitives':[prim],'extras':{'startIndexByComponent':self.parts}}]
        if name!='collision':
            doc['images']=[dict(name='PixPal '+k,bufferView=view(self.tex[k]),mimeType='image/png') for k in ['BaseColor','Emission','ORM']]
            doc['textures']=[dict(source=i,sampler=0) for i in range(3)]
            doc['samplers']=[dict(magFilter=9728,minFilter=9728,wrapS=33071,wrapT=33071)]
            doc['materials']=[{'name':'PixPal / shared enamel and masonry',
                'pbrMetallicRoughness':{'baseColorTexture':{'index':0},'metallicRoughnessTexture':{'index':2}},
                'emissiveTexture':{'index':1},'emissiveFactor':[1,1,1],
                'extras':{'attributesSource':MAPS['Attributes'],'atlas':'128px source block, bonded masonry below; see masonry.py','roughness':'clamp(217 - 0.31 * smoothness8,64,217) / 255','metallic':'0.36 * red'}}]
            prim['material']=0
        blob.extend(bytes((-len(blob))%4))
        doc['buffers']=[dict(byteLength=len(blob))]
        head=json.dumps(doc,ensure_ascii=True,separators=(',',':')).encode()
        head+=b' '*((-len(head))%4)
        out=struct.pack('<4sII',b'glTF',2,28+len(head)+len(blob))+struct.pack('<I4s',len(head),b'JSON')+head+struct.pack('<I4s',len(blob),b'BIN\0')+blob
        path=BASE/'model'/f'{name}.glb'
        path.parent.mkdir(exist_ok=True)
        path.write_bytes(out)
        print(name, 'triangles',len(self.indices)//3,'vertices',len(self.pos),'bytes',len(out))
        return doc
