import json, subprocess, os
Z='/home/claude/zip/Audio Files TG3/TOP GOAL 3 '
raw=json.load(open('/home/claude/w_tracks_raw.json'))
# book label -> audio file (verified by the spoken intro: unit/page/exercise)
SBMAP={'W.2':'W.2','W.3':'W.3','W.4':'W.5','W.5':'W.6','1.6':'1.7','1.7':'1.8','1.8':'1.9','2.8':'2.9','3.4':'3.7'}
SBMAP.update({'4.6':'4.10','4.7':'4.11'})
out={}; jobs=[]
for n,v in raw.items():
    for x,y,sec,lab,p in v:
        if sec=='SB' and lab=='1.5' and int(n) in (36,41): continue
        src=SBMAP.get(lab,lab) if sec=='SB' else lab
        out.setdefault(n,[]).append([x,y,sec,lab]); jobs.append((sec,src,f'{sec}-{lab}'))
EXTRA=[(9,85.0,53.49,'SB','W.4','W.3k','Karaoke · Track W.3'),
       (39,16.5,80.8,'SB','3.4','35-5',"Student's Book · p. 35 Ex. 5 — Listen again and sing"),
       (53,7.0,86.0,'SB','4.6','49-7',"Student's Book · p. 49 Ex. 7 — Listen to the song again"),
       (104,5.6,10.3,'WB','3.3','3.3','Workbook · Track 3.3'),
       (116,5.6,10.3,'WB','4.3','4.3','Workbook · Track 4.3')]
for n,x,y,sec,src,lab,full in EXTRA:
    out.setdefault(str(n),[]).append([x,y,sec,lab,full]); jobs.append((sec,src,f'{sec}-{lab}'))
for sec,src,dst in jobs:
    o=f'/home/claude/w/tg3/tracks/{dst}.mp3'
    if not os.path.exists(o):
        subprocess.run(['ffmpeg','-v','error','-y','-i',f'{Z}{sec}/{src}.mp3','-ac','1','-ar','44100','-b:a','64k','-map_metadata','-1','-vn',o],check=True)
json.dump(out,open('/home/claude/w/tg3/tracks.json','w'))
print(len(jobs), sum(len(v) for v in out.values()))
