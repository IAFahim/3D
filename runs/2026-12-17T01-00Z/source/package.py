import hashlib,io,json,re,tarfile
from pathlib import Path
import numpy as np
from PIL import Image
B=Path(__file__).resolve().parents[1]
def get(name):return json.loads((B/'benchmark'/name).read_text())
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
checks=get('checks.json');timing=get('timings.json');geom=get('geometry.json')
ref=json.loads((B/'reference'/'registration.json').read_text())
for item in ref['images']:assert sha(B/'reference'/f"{item['name']}.png")==item['output_sha256']
for k,g in geom.items():assert g['coplanarSameFacingPairs']==0 and g['sha256']==sha(B/'model'/f'{k}.glb')
r1=Path(__import__('os').environ.get('SURMA_R1_ARCHIVE','.surma-r1-archive.tar.gz'))
roof={}
with tarfile.open(r1) if r1.exists() else __import__('contextlib').nullcontext(None) as old:
 for name,box in [('front',[320,286,525,356]),('right',[322,306,525,355]),('top',[274,229,568,308])]:
  bo=dict(view=name,boxXYXY=box)
  x0,y0,x1,y1=box
  def measure(img):
   a=np.array(img)[y0:y1,x0:x1,:3]
   return {'meanSRGB':np.round(a.mean((0,1)),3).tolist(),
           'stdSRGB':np.round(a.std((0,1)),3).tolist()}
  for part in ('reference','render'):
   bo['r2_'+part]=measure(Image.open(B/part/(name+'.png')))
   if old:
    path='runs/2026-12-17T01-00Z/'+part+'/'+name+'.png'
    bo['r1_'+part]=measure(Image.open(io.BytesIO(old.extractfile(path).read())))
  roof[name]=bo
(B/'benchmark'/'roof-color.json').write_text(json.dumps(roof,indent=2)+'\n')
p=B/'README.md';s=p.read_text()
s=s.replace('Round 1 candidate','Round 2 candidate')
s=s.replace('four-way oxide-red hip roof, short centered 2.10 m ridge','four-way slate-grey galvanized hip roof with a centered 2.26 m ridge')
s=s.replace('Side and front sill heights are different, as painted.','Front and side shutters share the 1.59 m sill and 2.79 m head seen in the reconciled reference.')
s=s.replace('1.49 m-deep','1.64 m-deep')
s=s.replace('oxidation changes gradually across sheet groups','cool zinc weathering changes gradually across sheet groups')
s=s.replace('python -B source/doors.py','python -B source/register.py reference/raw-triptych.png\npython -B source/doors.py')
s=s.replace('[Registration, source hashes and transforms](reference/registration.json)','[Original unwarped triptych](reference/raw-triptych.png) · [Exact per-view scales, source hashes and landmark residuals](reference/registration.json)')
pct=lambda n:f'{n*100:.2f}%'
a=', '.join(n+' '+pct(v['iou']) for n,v in checks['orthos'].items())
b=', '.join(pct(min(z['iou'] for z in v['samples'])) for v in checks['transitions'].values())
def one(pattern,new):
 global s
 s,count=re.subn(pattern,lambda m:new,s,count=1)
 assert count==1,pattern
one(r'Alpha-mask intersection over union at 50% threshold:[^\n]*',
 f'Alpha-mask intersection over union at 50% threshold: **{a}**. Round 2 restores a single shared eave datum for the front and right, and aligns the transparent top reference to the full stair nose. The shared eave remains at 3.376 m; the nominal roof ridge is now 5.83 m, the plinth advances 150 mm, and the stair rises and treads remain 3 × 160 mm and 300 mm. The right panel’s first tread differs by 3.27 px laterally and 0.25 px vertically. The generated top nose still projects 7.80 px farther than the model, and the generated front plinth edge is about 7.10 px high. Both differences stay visible, with no local image warp.')
s=s.replace('Each receives one documented image affine to normalize its framing; the top, side and front artwork are not painted over.','Each receives the documented registration and alpha cleanup described in the source record. The three panels are period-inspired art, not measured plans.')
s=s.replace('Small rear hall louver and divided front transom close off the attic while allowing air.','The small rear louver and front divided transom ventilate the central hall.')
s=s.replace('The side return beam and double post profile support the single roof over the porch, not a detached awning.',
 'The side return beam and double post profile support the single roof over the porch, not a detached awning. All 26 named exterior studs on each near LOD now cross the masonry visually and overlap their wall by 9 mm, with their lower ends seated on the 0.48 m plinth. The short rail and end faces sit inside the measured wall extents rather than hovering beside them.')
s=s.replace('louver air slots and downhill roof sections. The architectural checks',
 'louver air slots, 52 measured seated stud witnesses across both near LODs and downhill roof sections. An open galvanized trough under the front eave catches the projection over the entrance, falls 26 mm over 4.8 m on each side, and releases via two angled open spouts at x=±4.989 m off the plinth, clear of the steps. Seventeen vertical eave-drop witnesses and both downhill outlet sections are measured on the exact GLB. There is no closed pipe that would require assuming water can pass through a solid surface. The architectural checks')
if (B/'benchmark'/'rejected-dense-weather-timings.json').exists():
 s=s.replace('## Rebuild','[Rejected dense weather-mesh timing](benchmark/rejected-dense-weather-timings.json): the first candidate subdivided every roof sheet into three weathering bands and exceeded the gate. The final roof gives most sheet groups one continuous finish and uses sparse two-band patches; no change to the 1,024-instance test fixture.\n\n## Rebuild')
s=s.replace('## Game package and transitions','[Approach and step detail](render/entry-detail.png) · [Open trough and right-side outlet close-up](render/gutter-detail.png)\n\n## Game package and transitions')
s=s.replace('"shell" "billboard"','"shell entry rain" "billboard"')
s=s.replace('dropping small corrugation, masonry and room detail.','dropping small corrugation, masonry and room detail; it retains the eave gutter. On the high-detail roof, oxidation changes gradually across sheet groups using the supplied palette, without adding any texture slot. [Same-coordinate roof sRGB patches](benchmark/roof-color.json) retain the before and after evidence.')
s=s.replace('It is a far-only visual asset','It retains the gutter as a thin fascia silhouette instead of the full profile. It is a far-only visual asset')
m='\n'.join(f"| {k} | {v['triangles']:,} | {v['vertices']:,} | {v['materialSlots']} | {v['bytes']:,} |" for k,v in checks['files'].items())
one(r'\| LOD0 \|[^\n]*\n\| LOD1 \|[^\n]*\n\| LOD2 \|[^\n]*\n\| collision \|[^\n]*',m)
one(r'Minimum paired silhouette IoU for the three comparisons: \*\*[^*]+\*\*',f'Minimum paired silhouette IoU for the three comparisons: **{b}**')
num=lambda n:f'{n:,.2f}'
raw=[]
for t in timing['modes']:
 agg=lambda key:' / '.join(num(t[key][i]) for i in ('median','p95','maximum'))
 name='Forced LOD0' if t['mode']=='forced' else 'Automatic LOD2'
 raw.append(f"| {name} | {num(t['sceneLoadMs'])} | {num(t['firstUncachedMs'])} | {agg('staticMs')} | {agg('movingMs')} | {num(t['encodingMs'])} |")
one(r'\| Forced LOD0 \|[^\n]*\n\| Automatic LOD2 \|[^\n]*','\n'.join(raw))
x,y=timing['modes']
f=f"{timing['cpu']}, Linux x86-64, {timing['threads']} software threads, {x['driver']['renderer']} / {x['driver']['api']}; {x['cellPitch']:g} m pitch, {x['sceneHeight']:.3f} m vertical span, ≥{min(x['minimumPixelsPerCell'],y['minimumPixelsPerCell'])} rendered px in every grid cell. The forced and automatic draws submit {x['trianglesSubmitted']:,} and {y['trianglesSubmitted']:,} triangles respectively."
one(r'AMD EPYC 9V74[^\n]*?triangles respectively\.',f)
p.write_text(s)
dst=B/'SHA256SUMS'
files=sorted((p.relative_to(B),p) for p in B.rglob('*') if p.is_file() and not p.name.startswith('.') and p!=dst)
dst.write_text(''.join(sha(p)+'  ./'+str(rel)+'\n' for (rel,p) in files))
print(a,b,'sealed',len(files),sha(dst))

