import hashlib,json
from pathlib import Path
B=Path(__file__).resolve().parents[1]
def get(name):return json.loads((B/'benchmark'/name).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=get('checks.json')
timing=get('timings.json')
geom=get('geometry.json')
reg=json.loads((B/'reference'/'registration.json').read_text())
for item in reg['images']:assert sha(B/'reference'/f"{item['name']}.png")==item['output_sha256']
for key,m in geom.items():
 assert m['coplanarSameFacingPairs']==0 and m['sha256']==sha(B/'model'/f'{key}.glb')
units=lambda n:f'{n:,.2f}'
raw=[]
for row in timing['modes']:
  name='Forced LOD0' if row['mode']=='forced' else 'Automatic LOD2'
  agg=lambda k:' / '.join(units(row[k][l]) for l in ('median','p95','maximum'))
  raw.append(f"| {name} | {units(row['sceneLoadMs'])} | {units(row['firstUncachedMs'])} | {agg('staticMs')} | {agg('movingMs')} | {units(row['encodingMs'])} |")
def percent(x):return f'{x*100:.2f}%'
a=', '.join(name+' '+percent(v['iou']) for name,v in checks['orthos'].items())
b=', '.join(percent(min(i['iou'] for i in v['samples'])) for v in checks['transitions'].values())
mesh=[]
for name,row in checks['files'].items():
 mesh.append(f"| {name} | {row['triangles']:,} | {row['vertices']:,} | {row['materialSlots']} | {row['bytes']:,} |")
x,y=timing['modes']
fixture=f"{timing['cpu']}, Linux x86-64, {timing['threads']} software threads, {x['driver']['renderer']} / {x['driver']['api']}; {x['cellPitch']:g} m pitch, {x['sceneHeight']:.3f} m vertical span, ≥{min(x['minimumPixelsPerCell'],y['minimumPixelsPerCell'])} rendered px in every grid cell. The forced and automatic draws submit {x['trianglesSubmitted']:,} and {y['trianglesSubmitted']:,} triangles respectively"
U=Path(B/'README.md')
s=U.read_text()
for k,v in dict(MATCH=a,LODS=b,LOD='\n'.join(mesh),TIMING='\n'.join(raw),GATE='All 42 timed frames finished within 1.000 s',FIXTURE=fixture).items():
 s=s.replace('@'+k+'@',v)
U.write_text(s)
dst=B/'SHA256SUMS'
files=sorted((p.relative_to(B),p) for p in B.rglob('*') if p.is_file() and not p.name.startswith('.') and p!=dst)
assert not ('@MATCH@' in s or '@GATE@' in s)
dst.write_text(''.join(sha(p)+'  ./'+str(rel)+'\n' for (rel,p) in files))
print(a,b,'sealed',len(files),sha(dst))
