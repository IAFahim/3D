"""Verify the four visible header zones, panel mouldings, and all seven structural seats."""
import json
import numpy as np
from PIL import Image
from audit import BASE, axis_hits, shape

def accents(folder):
    front, side = (np.array(Image.open(BASE/folder/f'{k}.png')) for k in ['front', 'right'])
    def band(image, y, x1, x2, w1, w2):
        g = image[y:y+5,:,1]
        return int(np.median(g[:,x1:x2]) - np.median(g[:,w1:w2]))
    scores = [band(front,340,228,284,298,325), band(front,340,583,637,539,568),
              band(front,326,390,475,487,511), band(side,336,436,499,391,415)]
    seams = []
    for low, high in [(355,400),(422,469)]:
        profile = np.median(front[low:high,:,1],axis=0)
        for k in [400,424,439,462]:
            x = k-2+int(np.argmin(profile[k-2:k+3]))
            contrast = int(np.median(profile[k-4:k+5]) - profile[x])
            seams.append(dict(x=x, valley=contrast))
    return dict(headerGreenVsWall=scores, stileEdges=seams)

def bearings():
    parts = {name:tri[...,[0,2,1]]*[1,-1,1] for name,tri in shape('LOD0')[2].items()}
    counts = {}
    for name,tri in parts.items():
        if 'louver' not in name and name!='Plastered door lintel':continue
        face = name.split()[0] if 'louver' in name else 'Front'
        mode = face in ('East','West')
        wall = parts[face+' earthen masonry']
        head = tri[-12:]
        depth = int(not mode)
        width = int(mode)
        a,b = head.min((0,1)),head.max((0,1))
        tests = 0
        assert abs(b[depth]-a[depth]-.24)<1e-6
        assert abs(b[2]-a[2]-.16)<1e-6
        assert abs(b[width]-a[width]-.30-(1.18 if name=='Plastered door lintel' else (.98 if mode else .87)))<1e-6
        # Check full embedment, both jamb caps, both ends and top contact.
        for x in (a[width]+.025,a[width]+.123,b[width]-.025,b[width]-.123):
            for d in (.02,.12,.22):
                p=[0.,0.,0.]
                p[width]=x;p[depth]=a[depth]+d
                seats=axis_hits(wall,p,2)
                hits=axis_hits(head,p,2)
                assert len(hits)==2 and np.allclose(hits,[a[2],b[2]],atol=2e-6)
                assert all(min(abs(seats-h))<2e-6 for h in hits)
                assert not np.any((seats>a[2]+1e-6)&(seats<b[2]-1e-6))
                p[2]=a[2]-.09
                assert np.allclose(axis_hits(wall,p,depth),[a[depth],b[depth]],atol=2e-6)
                tests+=1
        counts[name]=tests
    assert len(counts)==7
    return counts

if __name__=='__main__':
    gold, test=map(accents,['reference','render'])
    a,b=gold['headerGreenVsWall'],test['headerGreenVsWall']
    assert max(abs(x-y) for x,y in zip(a,b))<=10
    diffs=[abs(x['valley']-y['valley']) for x,y in zip(gold['stileEdges'],test['stileEdges'])]
    assert np.mean(diffs)<=12 and max(diffs)<=24 and min(t['valley'] for t in test['stileEdges'])>=16
    assert max(abs(x['x']-y['x']) for x,y in zip(gold['stileEdges'],test['stileEdges']))<=2
    result=dict(reference=gold,render=test,greenEdgeMeanAbsoluteError=float(np.mean(diffs)),seatSamples=bearings())
    print(result)
    (BASE/'benchmark'/'facade.json').write_text(json.dumps(result,indent=2)+'\n')
    bounds=[('front',(200,323,307,438)),('front',(378,323,486,492)),('right',(416,318,522,437))]
    scale=3
    board=Image.new('RGBA',((sum(b[2]-b[0] for _,b in bounds)+12)*scale,(2*169+6)*scale),(0,0,0,0))
    for row,tag in enumerate(['reference','render']):
        x=0
        for direction,bbox in bounds:
            picture=Image.open(BASE/tag/(direction+'.png')).crop(bbox)
            picture=picture.resize((picture.width*scale,picture.height*scale),Image.Resampling.NEAREST)
            board.paste(picture,(x,row*175*scale))
            x+=picture.width+6*scale
    board.save(BASE/'benchmark'/'facade.png',optimize=True)
