import pymupdf as fitz, re, json, sys
d=fitz.open('/home/claude/src/tg3.pdf')
ORIG=list(range(1,62))+[116]+list(range(121,176))
R=re.compile(r'^(W|[1-4])\.(\d{1,2})$')
out={}
for n,p in enumerate(ORIG,1):
    pg=d[p-1]; W,H=pg.rect.width,pg.rect.height
    for x0,y0,x1,y1,w,*_ in pg.get_text('words'):
        m=R.match(w.strip())
        if m:
            sec='WB' if p>=121 else 'SB'
            out.setdefault(n,[]).append([round((x0+x1)/2/W*100,2),round((y0+y1)/2/H*100,2),sec,w.strip(),p])
for k,v in out.items(): print(k,v)
json.dump(out,open('/home/claude/w_tracks_raw.json','w'))
