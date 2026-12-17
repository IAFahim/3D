"""Barind fixture: actual glTF buffers, one instanced draw per asset, full synchronous RGBA8 readback.
Requires Linux with EGL and GLES3 (Mesa llvmpipe is supported), Python 3.10+, NumPy and Pillow.
"""
import ctypes as C, json, io, os, time, struct, hashlib, math, platform, sys
from pathlib import Path
import numpy as np
from PIL import Image

BASE=Path(__file__).resolve().parents[1]
OUT=BASE/'benchmark'
OUT.mkdir(exist_ok=True)
W,H,N=1920,1080,32
T=time.perf_counter_ns
I,U,V,F,S=C.c_int,C.c_uint,C.c_void_p,C.c_float,C.c_char_p
def bind(lib,name,r,*args):
    fn=getattr(lib,name);fn.restype=r;fn.argtypes=args
    return fn
def initialize():
    os.environ.setdefault('EGL_PLATFORM','surfaceless')
    e=C.CDLL('libEGL.so.1')
    a=lambda *n:(I*len(n))(*n)
    d=bind(e,'eglGetDisplay',V,V)(None)
    if not d or not bind(e,'eglInitialize',U,V,V,V)(d,None,None):raise RuntimeError('No EGL display')
    cfg=V(); n=I()
    conf=a(0x3033,1,0x3040,0x40,0x3024,8,0x3023,8,0x3022,8,0x3021,8,0x3025,24,0x3038)
    assert bind(e,'eglChooseConfig',U,V,V,V,I,V)(d,conf,C.byref(cfg),1,C.byref(n)) and n.value==1
    assert bind(e,'eglBindAPI',U,U)(0x30a0)
    ctx=bind(e,'eglCreateContext',V,V,V,V,V)(d,cfg,None,a(0x3098,3,0x3038))
    surf=bind(e,'eglCreatePbufferSurface',V,V,V,V)(d,cfg,a(0x3057,W,0x3056,H,0x3038))
    assert ctx and surf and bind(e,'eglMakeCurrent',U,V,V,V,V)(d,surf,surf,ctx)
    return e,d,ctx,surf
def gltf(filename):
    buf=filename.read_bytes()
    ident,version,total,n,key=struct.unpack_from('<4s4I',buf)
    assert ident==b'glTF' and version==2 and total==len(buf)
    doc=json.loads(buf[20:20+n]);raw=memoryview(buf)[28+n:]
    def view(i):
        v=doc['bufferViews'][i];o=v.get('byteOffset',0)
        assert not v.get('byteStride')
        return raw[o:o+v['byteLength']]
    def attr(i):
        a=doc['accessors'][i]
        dt={5126:'<f4',5121:'u1',5123:'<u2',5125:'<u4'}[a['componentType']]
        components={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        data=np.frombuffer(view(a['bufferView']),dt,count=a['count']*components,offset=a.get('byteOffset',0))
        return data.reshape(-1,components)
    assert len(doc['nodes'])==1 and set(doc['nodes'][0])=={'mesh','name'} and len(doc['meshes'][0]['primitives'])==1
    p=doc['meshes'][0]['primitives'][0];a=p['attributes']
    vb=[attr(a[q]) for q in ('POSITION','NORMAL','TEXCOORD_0','COLOR_0')]
    ib=attr(p['indices']);assert ib.max()<len(vb[0]) and len(ib)%3==0
    mat=doc['materials'][0];pbr=mat['pbrMetallicRoughness']
    tex=[];texlen=[]
    for src in (pbr['baseColorTexture'],mat['emissiveTexture'],pbr['metallicRoughnessTexture']):
        t=doc['textures'][src['index']]; img=doc['images'][t['source']]
        data=view(img['bufferView']);texlen.append(len(data))
        tex.append(np.asarray(Image.open(io.BytesIO(data)).convert('RGBA')))
    return vb,ib,tex,dict(file=filename.name,sha256=hashlib.sha256(buf).hexdigest(),
        bytes=len(buf),texBytes=sum(texlen),triangles=len(ib)//3,vertices=len(vb[0]),
        materialSlots=len(doc['materials']),drawCalls=1)
VERT="""#version 300 es
precision highp float;
layout(location=0) in vec3 position;
layout(location=1) in vec3 normal;
layout(location=2) in vec2 uv;
layout(location=3) in vec4 tint;
uniform mat4 vp;
uniform float spacing;
out vec3 N;
out vec2 tc;
out vec3 grade;
void main(){
  vec2 cell=vec2(gl_InstanceID%32,gl_InstanceID/32)-vec2(15.5);
  gl_Position=vp*vec4(position+vec3(cell.x*spacing,0.,cell.y*spacing),1.);
  N=normal;tc=uv;grade=tint.rgb;
}"""
FRAG="""#version 300 es
precision highp float;
in vec3 N;
in vec2 tc;
in vec3 grade;
uniform sampler2D baseColor;
uniform sampler2D emission;
uniform sampler2D orm;
uniform vec3 eye;
layout(location=0) out vec4 result;
void main(){
 vec3 q=texture(orm,tc).rgb;
 vec3 n=normalize(N);
 vec3 l=normalize(vec3(-.42,.83,.52));
 vec3 h=normalize(l+eye);
 vec3 c=texture(baseColor,tc).rgb*grade;
 vec3 f=mix(vec3(.04),c,q.b);
 float d=max(0.,dot(n,l));
 vec3 spec=f*pow(max(0.,dot(n,h)),mix(80.,6.,q.g));
 vec3 lit=c*((.25+.16*n.y)+.83*d)*(1.-.28*q.b)+.48*spec+texture(emission,tc).rgb;
 result=vec4(pow(max(lit,vec3(.0)),vec3(.454545)),1.);
}"""
def run(mode,mixture=None):
    paths={'barind':BASE/'model'}
    if mixture is not None:
        paths.update(delta=mixture/'delta',conch=mixture/'conch')
    buckets=len(paths)
    instances=[len(range(i,N*N,buckets)) for i in range(buckets)]
    vert=VERT
    if mixture is not None:
        vert=vert.replace('uniform float spacing;', 'uniform float spacing; uniform int lane;').replace('vec2 cell=vec2(gl_InstanceID%32,gl_InstanceID/32)', 'int cellId=gl_InstanceID*3+lane; vec2 cell=vec2(cellId%32,cellId/32)')
    setup=T()
    e,d,ctx,surf=initialize()
    lib=C.CDLL('libGLESv2.so.2')
    def gl(n,r,*args):return bind(lib,'gl'+n,r,*args)
    info=gl('GetString',S,U)
    identity=dict(vendor=info(0x1f00).decode(),renderer=info(0x1f01).decode(),api=info(0x1f02).decode())
    check=gl('GetError',U)
    def alloc(thing):
        u=U()
        gl('Gen'+thing,None,I,V)(1,C.byref(u))
        assert u.value
        return u.value
    prog=gl('CreateProgram',U)()
    for tag,src in [(0x8b31,vert),(0x8b30,FRAG)]:
        shader=gl('CreateShader',U,U)(tag)
        gl('ShaderSource',None,U,I,V,V)(shader,1,C.byref(S(src.encode())),None)
        gl('CompileShader',None,U)(shader)
        val=I();gl('GetShaderiv',None,U,U,V)(shader,0x8b81,C.byref(val))
        if val.value!=1:
            err=C.create_string_buffer(1024);gl('GetShaderInfoLog',None,U,I,V,V)(shader,1024,None,err)
            raise RuntimeError(err.value)
        gl('AttachShader',None,U,U)(prog,shader)
    gl('LinkProgram',None,U)(prog)
    val=I();gl('GetProgramiv',None,U,U,V)(prog,0x8b82,C.byref(val))
    assert val.value==1
    gl('UseProgram',None,U)(prog)
    uniforms={k:gl('GetUniformLocation',I,U,S)(prog,k.encode()) for k in ['vp','spacing','eye','baseColor','emission','orm']}
    assert min(uniforms.values())>=0
    layout=[];infoByKey={};mins=[];maxs=[]
    for identityKey,folder in paths.items():
        buffers=[];statistics=[];ids=[]
        for name in ['LOD0','LOD1','LOD2']:
            vb,ib,tex,stats=gltf(folder/(name+'.glb'))
            if identityKey!='barind':
                assert pinned[identityKey][name]==stats['sha256']
            vao=alloc('VertexArrays')
            gl('BindVertexArray',None,U)(vao)
            for i,a in enumerate(vb+[ib]):
                target=0x8892 if i<4 else 0x8893
                gl('BindBuffer',None,U,U)(target,alloc('Buffers'))
                gl('BufferData',None,U,C.c_ssize_t,V,U)(target,a.nbytes,a.ctypes.data,0x88e4)
                if i<4:
                    gl('EnableVertexAttribArray',None,U)(i)
                    gl('VertexAttribPointer',None,U,I,U,U,I,V)(i,a.shape[1],5121 if i==3 else 5126,int(i==3),0,None)
            if not buffers:
                low=vb[0].min(0);high=vb[0].max(0)
                extent=high-low
                center=(high+low)/2.
                spacing=float(math.ceil(max(extent[0],extent[2])*1.14*10.)/10.)
                gl('Uniform1f',None,I,F)(uniforms['spacing'],spacing)
                for i,im in enumerate(tex):
                    gl('ActiveTexture',None,U)(0x84c0+i)
                    ids.append(alloc('Textures'))
                    gl('BindTexture',None,U,U)(0x0de1,ids[-1])
                    for p,value in [(0x2800,0x2600),(0x2801,0x2600),(0x2802,0x812f),(0x2803,0x812f)]:
                        gl('TexParameteri',None,U,U,I)(0x0de1,p,value)
                    gl('TexImage2D',None,U,I,I,I,I,I,U,U,V)(0x0de1,0,0x8c43 if i<2 else 0x8058,im.shape[1],im.shape[0],0,0x1908,5121,im.ctypes.data)
                    gl('Uniform1i',None,I,I)(uniforms[['baseColor','emission','orm'][i]],i)
            else:
                assert all(np.array_equal(a,b) for a,b in zip(tex,firstTex))
                assert max(abs(vb[0].min(0)-low))<.12 and max(abs(vb[0].max(0)-high))<.12
            firstTex=tex
            buffers.append((vao,len(ib),5123 if ib.itemsize==2 else 5125))
            statistics.append(stats)
        layout.append((buffers,ids))
        infoByKey[identityKey]=statistics
        mins.append(low);maxs.append(high)
    statistics=infoByKey['barind']
    low=np.min(mins,axis=0);high=np.max(maxs,axis=0);extent=high-low;center=(high+low)/2.
    spacing=float(math.ceil(max(extent[0],extent[2])*1.14*10.)/10.)
    gl('Uniform1f',None,I,F)(uniforms['spacing'],spacing)
    if mixture is not None:
        lane=gl('GetUniformLocation',I,U,S)(prog,b'lane')
        assert lane>=0
        setLane=gl('Uniform1i',None,I,I);active=gl('ActiveTexture',None,U);bindtex=gl('BindTexture',None,U,U)
    gl('Viewport',None,I,I,I,I)(0,0,W,H)
    for state in [0x0b71,0x0b44]:gl('Enable',None,U)(state)
    gl('Disable',None,U)(0x0bd0)
    gl('ClearColor',None,F,F,F,F)(.12,.18,.21,0.)
    mat=gl('UniformMatrix4fv',None,I,I,U,V)
    eye=gl('Uniform3f',None,I,F,F,F)
    draw=gl('DrawElementsInstanced',None,U,I,U,V,I)
    bindvao=gl('BindVertexArray',None,U)
    clear=gl('Clear',None,U)
    read=gl('ReadPixels',None,I,I,I,I,U,U,V)
    finish=gl('Finish',None)
    pixels=np.empty((H,W,4),np.uint8)
    finish()
    assert check()==0
    startup=(T()-setup)/1e6
    height=spacing*N*1.022
    def frame(tilt=0.,yaw=0.):
        begin=T()
        # Tilt zero looks from +Y straight down, with -Z up.
        sight=np.array([math.sin(tilt)*math.sin(yaw),math.cos(tilt),math.sin(tilt)*math.cos(yaw)])
        right=np.array([math.cos(yaw),0.,-math.sin(yaw)])
        up=np.cross(sight,right)
        scene_height=height*(abs(math.sin(yaw))+abs(math.cos(yaw)))
        a=np.eye(4)
        a[:3,:3]=np.vstack([right*(2*H/W/scene_height),up*(2/scene_height),-sight/height])
        a[:3,3]=-a[:3,:3]@center
        xf=np.ascontiguousarray(a.T,np.float32)
        screen=float(max(extent[0],extent[2])*H/scene_height)
        lod=0 if mode=='forced' or screen>=320 else 1 if screen>=88 else 2
        clear(0x4100)
        mat(uniforms['vp'],1,0,xf.ctypes.data);eye(uniforms['eye'],*sight)
        for index,(buffers,ids) in enumerate(layout):
            vao,num,dtype=buffers[lod]
            bindvao(vao)
            if mixture is not None:
                setLane(lane,index)
                for i,value in enumerate(ids):
                    active(0x84c0+i);bindtex(0x0de1,value)
            draw(4,num,dtype,None,instances[index])
        read(0,0,W,H,0x1908,5121,pixels.ctypes.data)
        finish(); elapsed=(T()-begin)/1e6
        assert check()==0
        return elapsed,lod,screen
    elapsed,lod,sz=frame()
    first=pixels.copy()
    def count(px):
        mask=px[:,:,3]>0
        y,x=np.nonzero(mask)
        i=np.floor((x+.5-W/2)/(spacing*H/height)+N/2).astype(int)
        j=np.floor((y+.5-H/2)/(spacing*H/height)+N/2).astype(int)
        assert min(i.min(),j.min())>=0 and max(i.max(),j.max())<N
        counts=np.bincount(i+j*N,minlength=N*N)
        assert counts.min()>0 and min(x.min(),y.min(),W-1-x.max(),H-1-y.max())>0
        return int(np.count_nonzero(counts)),int(counts.min())
    visible,minPixels=count(first)
    samples=[frame()[0] for _ in range(10)]
    assert np.array_equal(first,pixels)
    times=[];checks=set()
    for i in range(10):
        dt,_,_=frame(math.radians(4+i*.55),math.radians(1.+i*.4))
        times.append(dt)
        checks.add(hashlib.sha256(pixels).hexdigest())
    assert len(checks)==10
    encode=T()
    Image.fromarray(first[::-1,:,:3]).save(OUT/(('mixed-' if mixture else '')+mode+'.png'))
    enc_ms=(T()-encode)/1e6
    def summary(v):
        return dict(samples=v,median=float(np.median(v)),p95=float(np.percentile(v,95)),maximum=max(v))
    gl('Finish',None)()
    bind(e,'eglMakeCurrent',U,V,V,V,V)(d,None,None,None)
    bind(e,'eglDestroySurface',U,V,V)(d,surf);bind(e,'eglDestroyContext',U,V,V)(d,ctx)
    bind(e,'eglTerminate',U,V)(d)
    return dict(mode=mode,driver=identity,sceneLoadMs=startup,encodingMs=enc_ms,firstUncachedMs=elapsed,staticMs=summary(samples),
        movingMs=summary(times),selectedLOD=lod,buildingSpanPx=sz,modelBounds=[low.tolist(),high.tolist()],
        columns=N,rows=N,visible=visible,minimumPixelsPerCell=minPixels,sceneHeight=height,cellPitch=spacing,
        sceneBounds=[(low-np.array([spacing*15.5,0,spacing*15.5])).tolist(),(high+np.array([spacing*15.5,0,spacing*15.5])).tolist()],
        trianglesSubmitted=sum(infoByKey[k][lod]['triangles']*n for k,n in zip(paths,instances)),drawCalls=buckets,lods=statistics,
        assets=infoByKey,counts=dict(zip(paths,instances)),
        gatePassed=max([elapsed]+samples+times)<=1000.)
if __name__=='__main__':
    if not __debug__: raise RuntimeError('Verification requires Python assertions')
    mixture=Path(sys.argv[2]) if len(sys.argv)==3 and sys.argv[1]=='--mixed-dir' else None
    pinned=json.loads((BASE/'source'/'mixed-pins.json').read_text()) if mixture else {}
    report=dict(runtime='Mesa EGL OpenGL ES 3, offscreen RGBA8 + depth24, 1920x1080, 1x, nearest, backface cull, shared atlas PBR approximation',platform=platform.platform(),
        python=platform.python_version(),numpy=np.__version__,cpu=next((line.strip().split(':',1)[1].strip() for line in Path('/proc/cpuinfo').read_text().splitlines() if line.startswith('model name')),'unknown'),
        cpuAffinity=sorted(os.sched_getaffinity(0)),threads=os.getenv('LP_NUM_THREADS','driver default'),startup='Per mode: initialize EGL, shader setup, GLB load, GPU upload and finish, no warm-up draws',
        timing='Wall ms: camera set, clear, one instanced draw per geometry, ReadPixels all RGBA, Finish. Encoding excluded. Moving: 10 views, tilt 4..8.95 degrees; yaw 1..4.6 degrees.',
        repeatedInstance=mixture is None,modes=[])
    for mode in ['forced','auto']:
        m=run(mode,mixture)
        report['modes'].append(m)
        print(mode,m['driver'],m['firstUncachedMs'],m['staticMs']['median'],m['movingMs']['maximum'],m['gatePassed'],flush=True)
        (OUT/('mixed.json' if mixture else 'timings.json')).write_text(json.dumps(report,indent=2)+'\n')
    assert all(k['gatePassed'] for k in report['modes'])
