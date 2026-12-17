"""Seal the pinned Round 3 candidate after geometry, Blender and EGL checks."""
import hashlib,json,re
from pathlib import Path
import numpy as np
from PIL import Image
B=Path(__file__).resolve().parents[1]

def ship():
 h=lambda b:hashlib.sha256(b).hexdigest()
 sha=lambda p:h(p.read_bytes())
 read=lambda n:json.loads((B/'benchmark'/n).read_text())
 checks=read('checks.json');times=read('timings.json');geometry=read('geometry.json');physical=read('physical.json')
 fixes=read('round-3-geometry.json');selection=read('right-reference-candidates.json')
 reg=json.loads((B/'reference'/'registration.json').read_text())
 hashes={n:sha(B/'model'/f'{n}.glb') for n in ('LOD0','LOD1','LOD2','collision','interactive','interactive-collision')}
 assert hashes['LOD0']==selection['modelSHA256']==fixes['roofSeatsAndReturn']['LOD0']['inputSHA256']==physical['visual']['inputSHA256']
 assert hashes['LOD1']==fixes['roofSeatsAndReturn']['LOD1']['inputSHA256']==fixes['singleSidedShutters']['inputSHA256']
 assert sum(i['triangles'] for i in fixes['singleSidedShutters']['facades'])==264
 assert all(i['inputSHA256']==hashes['interactive'] for i in fixes['allPosesEntryHardware'])
 assert hashes['collision']==physical['collision']['inputSHA256']
 for n,item in geometry.items():
  assert item['sha256']==hashes[n] and item['coplanarSameFacingPairs']==0
 for item in reg['images']:
  assert sha(B/item['path'])==item['output_sha256']
  assert sha(B/'reference'/item['source'])==item['source_sha256']
 for v in selection['candidates'].values():assert sha(B/'reference'/v['source'])==v['source_sha256']
 for n in ('BaseColor','Emission','Attributes'):
  assert sha(B.parents[1]/f'ImphenziaPixPal_{n}.png')==fixes['paletteHashes'][n]
 assert len(times['modes'])==2
 for mode in times['modes']:
  assert len(mode['staticMs']['samples'])==len(mode['movingMs']['samples'])==10
  assert all(0<n<=1000 for n in [mode['firstUncachedMs'],*mode['staticMs']['samples'],*mode['movingMs']['samples']])
  assert mode['visible']==1024 and mode['rows']==mode['columns']==32 and mode['gatePassed']
  assert [k['sha256'] for k in mode['lods']]==[hashes[f'LOD{n}'] for n in (0,1,2)]
 assert times['modes'][0]['selectedLOD']==0

 patches={}
 for v,box in (('front',[320,286,525,356]),('right',[322,306,525,355]),('top',[274,229,568,308])):
  x0,y0,x1,y1=box;parts={}
  for k in ('reference','render'):
   a=np.asarray(Image.open(B/k/(v+'.png')))
   p=a[y0:y1,x0:x1]
   assert (p[:,:,3]>=128).all()
   parts[k]=dict(meanSRGB=np.round(p[:,:,:3].mean((0,1)),3).tolist(),
                  stdSRGB=np.round(p[:,:,:3].std((0,1)),3).tolist())
  patches[v]=dict(boxXYXY=box,**parts)
 (B/'benchmark'/'roof-color.json').write_text(json.dumps(patches,indent=2)+'\n')

 readme=B/'README.md'
 s=readme.read_text()
 s=s.replace('Round 2 candidate','Round 3 candidate',1)
 s=s.replace(' [Original unwarped triptych](reference/raw-triptych.png) ·',
             ' [Original front/top triptych](reference/raw-triptych.png) · [Independent right elevation](reference/raw-right-r3.png) · [Both right-reference candidates](benchmark/right-reference-candidates.json) ·')
 s=s.replace('The three panels are period-inspired art','The selected panels are period-inspired art')
 def one(pattern,new):
  nonlocal s
  s,mut=re.subn(pattern,lambda m:new,s,count=1)
  assert mut==1,pattern
 pct=lambda i:f'{100*i:.2f}%'
 iou=', '.join(n+' '+pct(v['iou']) for n,v in checks['orthos'].items())
 lod_iou=', '.join(pct(min(z['iou'] for z in v['samples'])) for v in checks['transitions'].values())
 one(r'Alpha-mask intersection over union at 50% threshold:[^\n]*',
  f'Alpha-mask intersection over union at 50% threshold: **{iou}**. The right comparison now uses an independently generated orthographic side with neither a perspective deck nor an extra copper pipe. It remains illustrative. In the 840px registered pair, the measured right reference apex is 10.44 px higher and 4.36 px right of the nominal model; the first tread starts 13.44 px farther inward and 3.51 px lower. The artwork’s plinth edge, post widths and several colours also differ. Front and right retain a shared 3.376 m eave datum. The three steps still rise 160 mm and run 300 mm each, with an unchanged 0.48 m plinth and clearer contrasting tread tops. The overhead render shows only two treads: the upper one lies under the front eave and gutter, although the source illustration shows three. The original Round 2 side and both complete, unwarped Round 3 alternatives are retained.')
 s=s.replace('Surface-mounted porch door hinges have fixed and moving annular barrels around a pin with separate visible ends.','Surface-mounted porch door hinges have fixed and moving annular barrels around a pin with separate visible ends. Both leaves now have a 3 mm hardware seating into the timber on each face and 5 mm of grip seating into each fixing plate.')
 s=s.replace('The architectural checks test the game asset, not code compliance or load bearing.',
  '[Round 3 geometry witnesses](benchmark/round-3-geometry.json) check all 264 one-sided LOD1 louver faces are visible from outside, all four entry handle assemblies (181 poses each), and the physical veranda joints. The outer rafters now turn at the actual hip and overlap the roof lining by 7 mm at all 120 sampled points on the two near LODs. Their raised ties make contact while the rafters clear the lower horizontal beam. Both narrow side frame headers seat 64 mm into the wall and 9 mm into the face beam and leave 2.575 m of headroom. The architectural checks test the game asset, not code compliance or load bearing.')
 m='\n'.join(f"| {n} | {v['triangles']:,} | {v['vertices']:,} | {v['materialSlots']} | {v['bytes']:,} |" for n,v in checks['files'].items())
 one(r'\| LOD0 \|[^\n]*\n\| LOD1 \|[^\n]*\n\| LOD2 \|[^\n]*\n\| collision \|[^\n]*',m)
 s=s.replace('keeps the louver profiles and large roof flashing','keeps the outward-facing louver profiles and large roof flashing')
 s=s.replace('oxidation changes gradually','cool zinc weathering changes gradually')
 s=s.replace('retain the before and after evidence.','show measured lighting and colour differences, not a claim of exact colour identity.')
 one(r'Minimum paired silhouette IoU for the three comparisons: \*\*[^*]+\*\*',f'Minimum paired silhouette IoU for the three comparisons: **{lod_iou}**')
 rows=[]
 f=lambda v:f'{v:,.2f}'
 for v in times['modes']:
  tag='Forced LOD0' if v['mode']=='forced' else 'Automatic LOD2'
  series=lambda key:' / '.join(f(v[key][k]) for k in ('median','p95','maximum'))
  rows.append(f"| {tag} | {f(v['sceneLoadMs'])} | {f(v['firstUncachedMs'])} | {series('staticMs')} | {series('movingMs')} | {f(v['encodingMs'])} |")
 one(r'\| Forced LOD0 \|[^\n]*\n\| Automatic LOD2 \|[^\n]*','\n'.join(rows))
 a,c=times['modes']
 line=f"{times['cpu']}, Linux x86-64, {times['threads']} software threads, {a['driver']['renderer']} / {a['driver']['api']}; {a['cellPitch']:g} m pitch, {a['sceneHeight']:.3f} m vertical span, ≥{min(a['minimumPixelsPerCell'],c['minimumPixelsPerCell'])} rendered px in every grid cell. The forced and automatic draws submit {a['trianglesSubmitted']:,} and {c['trianglesSubmitted']:,} triangles respectively."
 one(r'AMD EPYC 9V74[^\n]*?triangles respectively\.',line)
 one(r'\[Rejected dense weather-mesh timing\][^\n]*',
  'The exact earlier failed dense-weather experiment and the Round 2 timings are retained with their own immutable review checkpoint. Neither is used as a measurement of the revised Round 3 mesh.')
 s=s.replace('python -B source/register.py reference/raw-triptych.png',
             'python -B source/register.py reference/raw-triptych.png --right-elevation reference/raw-right-r3.png')
 s=s.replace('python -B source/physics.py','python -B source/physics.py\npython -B source/r3_audit.py')
 s=s.replace('Review and publication apply only to the dated branch; this candidate has not passed the independent panel.',
             'This candidate awaits independent review. Models and assets stay on the dated branch even after approval; the main branch receives only the listing and status.')
 readme.write_text(s)
 dst=B/'SHA256SUMS'
 paths=sorted((p.relative_to(B),p) for p in B.rglob('*') if p.is_file() and not p.name.startswith('.') and p!=dst and p.name!='DRAFT.md')
 dst.write_text(''.join(sha(p)+'  ./'+str(rel)+'\n' for rel,p in paths))
 print('Round 3 room model candidate sealed',len(paths),sha(dst),iou,lod_iou)

if __name__=='__main__':ship()

