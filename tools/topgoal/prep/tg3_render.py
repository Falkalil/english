import pymupdf as fitz, json
from PIL import Image
d=fitz.open('/home/claude/src/tg3.pdf')
ORIG=list(range(1,62))+[116]+list(range(121,176))
json.dump(ORIG,open('/home/claude/w/tg3/orig.json','w'))
for n,p in enumerate(ORIG,1):
    pg=d[p-1]; z=1101/pg.rect.width
    pix=pg.get_pixmap(matrix=fitz.Matrix(z,z))
    im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
    im.save(f'/home/claude/w/tg3/pages/{n}.webp','WEBP',quality=72,method=6)
print(len(ORIG), im.size)
