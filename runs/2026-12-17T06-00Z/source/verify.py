"""Check the GLB draw streams; pack the 48 real Cycles views; compare matched LOD silhouettes."""
from pathlib import Path
import os, json, hashlib, struct
import numpy as np
from PIL import Image
from benchmark import gltf
from mesh import BASE, maps
scratch=Path(os.environ.get('BARIND_INTERMEDIATES',BASE))
settings=json.loads((BASE/'cameras.json').read_text())
out=BASE/'benchmark'
out.mkdir(exist_ok=True)
def digest(data):return hashlib.sha256(data).hexdigest()
def inspect_glbs():
    files={}
    expected=maps()
    for lod in ['LOD0','LOD1','LOD2','collision']:
        f=BASE/'model'/(lod+'.glb')
        data=f.read_bytes()
        n=struct.unpack_from('<I',data,12)[0]
        doc=json.loads(data[20:20+n]);raw=data[28+n:]
        def view(idx):
            d=doc['bufferViews'][idx]
            a=d.get('byteOffset',0)
            return raw[a:a+d['byteLength']]
        if lod=='collision':
            prim=doc['meshes'][0]['primitives'][0]
            assert not doc.get('materials') and 'material' not in prim
            pos=np.frombuffer(view(0),'<f4').reshape(-1,3)
            normals=np.frombuffer(view(1),'<f4').reshape(-1,3)
            indices=np.frombuffer(view(2),'<u2')
            stats=dict(file=f.name,sha256=digest(data),bytes=len(data),vertices=len(pos),triangles=len(indices)//3,materialSlots=0,drawCalls=0,texBytes=0)
        else:
            (pos,normals,uv,colors),indices,texture,stats=gltf(f)
            for i,key in enumerate(['BaseColor','Emission','ORM']):
                assert expected[key]==view(doc['images'][i]['bufferView'])
            assert np.isfinite(uv).all() and uv.min()>0 and uv.max()<1
            assert np.max(np.abs(uv*128%1-.5))<1e-6
            stats['usedPaletteCells']=len(np.unique(uv,axis=0))
        assert np.isfinite(pos).all() and abs(pos[:,1].min())<1e-6
        tri=indices.reshape(-1,3)
        area=np.cross(pos[tri[:,1]]-pos[tri[:,0]],pos[tri[:,2]]-pos[tri[:,0]])
        assert np.min(np.linalg.norm(area,axis=1))>1e-8
        assert np.max(abs(np.linalg.norm(normals,axis=1)-1))<1e-5
        cos=(area*normals[tri[:,0]]).sum(1)/np.linalg.norm(area,axis=1)
        assert cos.min()>.99998,(lod,cos.min())
        stats.update(minimumNormalAlignment=float(cos.min()),bounds=[pos.min(0).tolist(),pos.max(0).tolist()])
        files[lod]=stats
    for field in ['vertices','triangles','bytes']:
        assert files['LOD0'][field]>files['LOD1'][field]>files['LOD2'][field]
    return files

def pair(a,b):
    p,q=np.array(a),np.array(b)
    assert p.shape==q.shape
    m=p[:,:,3]>=128;n=q[:,:,3]>=128
    union=m|n
    def bounds(s):
        y,x=np.where(s)
        return [int(x.min()),int(y.min()),int(x.max()),int(y.max())]
    both=m&n
    return dict(iou=round(float(both.sum()/union.sum()),6),
        coveragePixels=[int(m.sum()),int(n.sum())],extentPixels=[bounds(m),bounds(n)],
        meanAbsoluteRGB=round(float(np.abs(p[both,:3].astype(float)-q[both,:3]).mean()),3))
def png(path,size):
    im=Image.open(path)
    assert im.size==tuple(size) and im.mode=='RGBA'
    low,high=im.getchannel('A').getextrema()
    assert low==0 and high>=(250 if path.parent.name=='reference' else 255),path
    return im
def pairs():
    data={}
    for name,rig in settings['orthographic'].items():
        a,b=(png(BASE/folder/(name+'.png'),rig['size']) for folder in ['reference','render'])
        data[name]=pair(a,b)
    for name in ['top']+[f'{pre}{i:02d}' for i in range(settings['impostor']['frames']) for pre in ('','high/')]:
        png(BASE/'billboard'/(name+'.png'),settings['impostor']['size'])
    return data

def motions():
    ans={}
    for static,alt in (('LOD0','interactive'),('collision','interactive-collision')):
        def decode(k):
            raw=(BASE/'model'/(k+'.glb')).read_bytes()
            n=struct.unpack_from('<I',raw,12)[0]
            return json.loads(raw[20:20+n]),memoryview(raw)[28+n:],digest(raw)
        d,s,h=decode(static);a,b,k=decode(alt)
        for i,item in enumerate(d['bufferViews']):
            x,y=item.get('byteOffset',0),item['byteLength']
            assert s[x:x+y]==b[x:x+y]
        assert len(a['meshes'])==3 and len(a['animations'])==1
        anim=a['animations'][0]
        assert len(anim['channels'])==len(anim['samplers'])==2
        def idx(m,di,bi):
            p=m['primitives'][0]
            ac=di['accessors'][p['indices']]
            vi=di['bufferViews'][ac['bufferView']]
            sz=ac['count'];ofs=vi.get('byteOffset',0)+ac.get('byteOffset',0)
            code='<u2' if ac['componentType']==5123 else '<u4'
            return np.frombuffer(bi,code,count=sz,offset=ofs).reshape(-1,3)
        orig=idx(d['meshes'][0],d,s)
        ar=np.concatenate([idx(m,a,b) for m in a['meshes']])
        conv=lambda q:sorted(tuple(int(x) for x in row) for row in q)
        assert conv(orig)==conv(ar)
        for v,ch in zip(settings['doors'],anim['channels']):
            sample=anim['samplers'][ch['sampler']]
            assert sample['interpolation']=='LINEAR'
            def stream(i):
                ar=a['accessors'][i];v0=a['bufferViews'][ar['bufferView']]
                raw=b[v0['byteOffset']:v0['byteOffset']+v0['byteLength']]
                return np.frombuffer(raw,'<f4').reshape(ar['count'],-1)
            rate=settings['entryTiming']['gltfKeysPerSecond']
            inputs=stream(sample['input'])[:,0]
            assert np.array_equal(inputs,np.linspace(0,2,2*rate+1,dtype='<f4'))
            quats=stream(sample['output'])
            theta=np.deg2rad(v['degreesOpenY'])*np.minimum(inputs,2.-inputs)/2
            assert np.max(np.abs(quats[:,1]-np.sin(theta)))<2e-7
            assert np.max(np.abs(quats[:,3]-np.cos(theta)))<2e-7
            n=a['nodes'][ch['target']['node']]
            assert n['translation']==v['pivot'] and ch['target']['path']=='rotation'
            c=a['nodes'][n['children'][0]]
            assert c['translation']==[-x for x in v['pivot']] and c['name']==v['name']
            origsize=d['meshes'][0]['extras']['startIndexByComponent']
            names=[i[0] for i in origsize];at=names.index(v['name'])
            beg=origsize[at][1]//3;end=origsize[at+1][1]//3
            assert np.array_equal(idx(a['meshes'][c['mesh']],a,b),orig[beg:end])
        ans[alt]=dict(sha256=k,sourceSHA256=h,numHinges=2,totalTriangles=len(ar),textureIdentity=True)
    return ans

def loop():
    rig=settings['orbit']
    imgs=[png(scratch/'.frames'/f'{i:02d}.png',rig['size']) for i in range(rig['frames'])]
    # A single shared palette keeps the tin and masonry colours consistent across the seam.
    swatches=Image.new('RGB',(128,96*len(imgs)))
    for i,p in enumerate(imgs):
        mask=p.getchannel('A')
        x,y,r,b=mask.point(lambda k:255 if k>=128 else 0).getbbox()
        assert min(x,y,p.width-r,p.height-b)>0
        swatches.paste(p.convert('RGB').resize((128,96)),(0,i*96))
    palette=swatches.quantize(240,method=Image.Quantize.MEDIANCUT)
    frames=[]
    for p in imgs:
        q=p.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE)
        q.paste(255,mask=p.getchannel('A').point(lambda k:255 if k<128 else 0))
        frames.append(q)
    dest=BASE/'orbit.gif'
    frames[0].save(dest,save_all=True,append_images=frames[1:],duration=90,loop=0,
        disposal=2,transparency=255,background=255,optimize=False)
    gif=Image.open(dest)
    assert gif.n_frames==len(imgs) and gif.info['loop']==0
    arr=[];keys=set()
    for i in range(gif.n_frames):
        gif.seek(i)
        image=gif.convert('RGBA')
        a=np.array(image)
        assert a[0,0,3]==0
        assert np.array_equal(a[:,:,3]>0,np.array(imgs[i])[:,:,3]>=128)
        a[a[:,:,3]==0]=0
        keys.add(digest(a.tobytes()))
        arr.append(a.astype(np.int16))
    assert len(keys)==len(imgs)
    delta=[round(float(np.abs(im-arr[i-1]).mean()),4) for i,im in enumerate(arr)]
    assert min(delta)>0 and delta[0]<max(delta[1:])*1.5
    return dict(uniqueFrames=len(keys),stepDegrees=360/len(keys),durationMs=len(keys)*90,
                seamDifference=delta[0],otherDifferences=[min(delta[1:]),max(delta[1:])],sha256=digest(dest.read_bytes()))
def switches():
    result={}
    # In this 11.7m-wide rig, 8.64m is the longest footprint dimension.
    # Compare at the same screen size as the cutover; never re-center on the asset at each LOD.
    for start,end,px in [('LOD0','LOD1',320),('LOD1','LOD2',88),('LOD2','impostor',16)]:
        size=round(px*11.7/8.64)
        h=round(size*.68);w=size
        grid=Image.new('RGBA',(4*w,4*h))
        checks=[]
        for i in range(8):
            row,col=divmod(i,4)
            images=[]
            for j,lod in enumerate([start,end]):
                folder=BASE/'billboard' if lod=='impostor' else scratch/'.checks'/lod
                slot=i*(settings['impostor']['frames']//8) if lod=='impostor' else i
                im=Image.open(folder/f'{slot:02d}.png').resize((size,size),Image.Resampling.LANCZOS)
                images.append(im)
                y=(size-h)//2
                grid.paste(im.crop((0,y,w,y+h)),(col*w,(2*row+j)*h))
            checks.append(pair(*images))
        file=f'{start}-{end}.png'
        grid.quantize(248,method=Image.Quantize.FASTOCTREE,dither=Image.Dither.NONE).save(out/file,optimize=True)
        result[file]=dict(azimuthStep=45,nominalFootprintPixels=px,samples=checks)
    return result
def fade_sweep():
    # Parallel centered renders are composited in premultiplied alpha; the two
    # source contributions must sum to 1 to avoid a flash on the roof edge.
    rows=[];data={}
    for start,end,px in [('LOD0','LOD1',320),('LOD1','LOD2',88),('LOD2','impostor',16)]:
        pair=[]
        for lod in [start,end]:
            folder=BASE/'billboard' if lod=='impostor' else scratch/'.checks'/lod
            slot=settings['impostor']['frames']//8 if lod=='impostor' else 1
            pair.append(Image.open(folder/f'{slot:02d}.png').convert('RGBa'))
        rendered=[]
        for i in range(17):
            t=i/16; d=t*t*(3-2*t)
            size=round(px*11.7/8.64*(1+.08*(1-2*t)))
            a,b=[im.resize((size,size),Image.Resampling.LANCZOS) for im in pair]
            blend=Image.blend(a,b,d).convert('RGBA')
            canvas=Image.new('RGB',(502,338) if px==320 else (150,165),'#232927')
            canvas.paste(blend,((canvas.width-size)//2,(canvas.height-size)//2),blend)
            rendered.append(canvas)
        rows.append(rendered)
        diffs=[float(np.abs(np.array(a,dtype=np.int16)-np.array(b,dtype=np.int16)).mean()) for a,b in zip(rendered,rendered[1:])]
        data[f'{start}-{end}']={'consecutiveMeanAbsoluteRGB':diffs,'method':'Smoothstep, filtered coverage; screen size +/-8%; azimuth 45'}
    frames=[]
    for a,b,c in zip(*rows):
        canvas=Image.new('RGB',(652,338),'#232927')
        canvas.paste(a);canvas.paste(b,(502,0));canvas.paste(c,(502,165));frames.append(canvas)
    colors=Image.fromarray(np.vstack([np.array(f.resize((160,80))) for f in frames])).quantize(216)
    imgs=[f.quantize(palette=colors,dither=Image.Dither.NONE) for f in frames]
    imgs[0].save(out/'switch.gif',save_all=True,append_images=imgs[1:]+imgs[-2:0:-1],duration=80,loop=0,optimize=False)
    return data

def view_continuity():
    result={}
    rig=settings['impostor'];n=rig['frames'];size=round(16*11.7/8.64)
    root=scratch/'.checks'/'LOD2'
    def load(folder,name):
        return Image.open(folder/(name+'.png')).convert('RGBa').resize((size,size),Image.Resampling.LANCZOS)
    draw=Image.new('RGB',(256,112),'#232927')
    for j,bucket in enumerate(['mid','high']):
        bill=BASE/'billboard'
        if bucket=='high':bill=bill/'high'
        stats=[]
        for i in range(n):
            gold=load(root/bucket,f'{i:02d}').convert('RGBA')
            a,b=load(bill,f'{i:02d}'),load(bill,f'{(i+1)%n:02d}')
            between=Image.blend(a,b,.5).convert('RGBA')
            stats.append(pair(gold,between))
            for k,im in enumerate([gold,between]):
                im=im.resize((28,28),Image.Resampling.NEAREST)
                x,y=32*(i%8),56*(i//8)+28*k
                draw.paste(im,(x,y),im)
        draw.save(out/f'impostor-azimuth-{bucket}.png',optimize=True)
        result[bucket]=stats
    top=load(root,'top').convert('RGBA');bill=load(BASE/'billboard','top').convert('RGBA')
    result['overhead']=pair(top,bill)
    top_check=Image.new('RGBA',(size*2,size))
    top_check.paste(top,(0,0));top_check.paste(bill,(size,0))
    top_check.resize((size*12,size*6),Image.Resampling.NEAREST).save(out/'impostor-overhead.png')
    return result

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required')
    data={'files':inspect_glbs(),'interactive':motions(),'orthos':pairs(),'orbit':loop(),'transitions':switches(),'sweeps':fade_sweep(),'impostorViews':view_continuity()}
    timings=json.loads((out/'timings.json').read_text())
    assert len(timings['modes'])==2
    for mode in timings['modes']:
        for n,row in enumerate(mode['lods']):assert data['files'][f'LOD{n}']['sha256']==row['sha256']
        assert mode['visible']==1024 and mode['rows']==mode['columns']==32 and mode['gatePassed'] and mode['minimumPixelsPerCell']>0 and len(mode['staticMs']['samples'])>=10 and len(mode['movingMs']['samples'])>=10
        real=[mode['firstUncachedMs']]+mode['staticMs']['samples']+mode['movingMs']['samples']
        assert all(0<v<=1000 for v in real) and (mode['mode']!='forced' or mode['selectedLOD']==0)
    (out/'checks.json').write_text(json.dumps(data,indent=2)+'\n')
    print(data['orthos'],data['orbit'])
    mix=out/'mixed.json'
    if mix.exists():
        pins=json.loads((BASE/'source'/'mixed-pins.json').read_text())
        modes=json.loads(mix.read_text())['modes']
        assert [v['mode'] for v in modes]==['forced','auto']
        for mode in modes:
            for n,row in enumerate(mode['lods']):assert data['files'][f'LOD{n}']['sha256']==row['sha256']
            for tag,p in pins.items():
                assert [v['sha256'] for v in mode['assets'][tag]]==[p[f'LOD{i}'] for i in range(3)]
            assert mode['visible']==1024 and mode['rows']==mode['columns']==32 and mode['gatePassed'] and mode['minimumPixelsPerCell']>0
            assert mode['drawCalls']==3
            real=[mode['firstUncachedMs']]+mode['staticMs']['samples']+mode['movingMs']['samples']
            assert len(real)==21 and all(0<v<1000 for v in real)
