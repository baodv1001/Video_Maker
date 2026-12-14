#!/usr/bin/env python3
"""ep001 draft: stills + camera moves + crossfades + Vietnamese captions + voice + soft pad. Usage: build_draft.py [W H out]"""
import json, re, subprocess, sys, os
W,H,OUT = (int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]) if len(sys.argv)>3 else (960,540,'draft-540p.mp4')
HERE=os.path.dirname(os.path.abspath(__file__)); EP=os.path.dirname(HERE)
FPS=25; LEAD=1.0; XF=0.5; END_TAIL=8.0
tm=json.load(open(f'{EP}/audio/voice-full-timing.json'))
T={t['turn']:(t['start'],t['dur']) for t in tm}
# shot -> (still, start time in voice time)
shots=[('S01',0),('S02',T['T1 Linh'][0]),('S03',T['T2 Linh'][0]),('S04',T['T3 Linh'][0]),('S05',T['T4 Linh'][0]),
 ('S06',T['T5 Linh'][0]),('S07',T['T6 Linh'][0]),('S08',T['T7 Linh'][0]),('S08b',T['T7 Khoa'][0]+7.0),('S09',T['T8 Linh'][0]),('S10',T['T9 Linh'][0]),
 ('S11',T['T10 Linh'][0]),('S12',T['T11 Linh'][0]),('S13',T['T12 Linh'][0]),('S14',T['S14 Linh'][0])]
voice_end=T['S14 Linh'][0]+T['S14 Linh'][1]
b=[LEAD+s for _,s in shots]; b[0]=0.0
b.append(LEAD+voice_end); total=LEAD+voice_end+END_TAIL
shots.append(('S15',0)); b.append(total)
# camera: kind per shot
cam={'S08b':'zoomR','S01':'in','S02':'in','S03':'panr','S04':'in','S05':'up','S06':'panl','S07':'in','S08':'in','S09':'panl','S10':'in','S11':'in','S12':'panr','S13':'in','S14':'out','S15':'in'}
def zp(kind,frames):
    z0,z1=(1.0,1.08)
    if kind=='out': z0,z1=1.08,1.0
    if kind in('panr','panl','up'): z0=z1=1.10
    zexpr=f"{z0}+({z1}-{z0})*on/{frames}"
    if kind=='zoomR': return f"1.55+0.1*on/{frames}","min(iw-iw/zoom,iw*0.69-(iw/zoom/2))","min(ih-ih/zoom,ih*0.56-(ih/zoom/2))"
    if kind=='panr': x=f"(iw-iw/zoom)*on/{frames}"; y="(ih-ih/zoom)/2"
    elif kind=='panl': x=f"(iw-iw/zoom)*(1-on/{frames})"; y="(ih-ih/zoom)/2"
    elif kind=='up': x="(iw-iw/zoom)/2"; y=f"(ih-ih/zoom)*(1-on/{frames})"
    else: x="iw/2-(iw/zoom/2)"; y="ih/2-(ih/zoom/2)"
    return zexpr,x,y
inputs=[];filt=[]
n=len(shots)
for i,(sid,_) in enumerate(shots):
    start=b[i]; end=b[i+1]
    dur=(end-start)+(XF if i<n-1 else 0)+(XF if i>0 else 0)
    frames=max(2,round(dur*FPS))
    inputs+=['-loop','1','-framerate',str(FPS),'-t',f'{dur:.3f}','-i',f'{EP}/stills/{sid[:3]}.png']
    z,x,y=zp(cam[sid],frames)
    filt.append(f"[{i}:v]scale=1920:1080:flags=lanczos,setsar=1,zoompan=z='{z}':x='{x}':y='{y}':d=1:s={W}x{H}:fps={FPS},format=yuv420p[v{i}]")
cur='v0'
for i in range(1,n):
    off=b[i]-XF/2
    filt.append(f"[{cur}][v{i}]xfade=transition=fade:duration={XF}:offset={off:.3f}[x{i}]"); cur=f'x{i}'
filt.append(f"[{cur}]noise=alls=5:allf=t,fade=t=in:st=0:d=1.2,fade=t=out:st={total-3:.2f}:d=3"+('' if os.environ.get('NOCAP') else ',ass=captions.ass')+"[vout]")
# captions (ASS)
def chunks(text,maxc=70):
    sents=re.split(r'(?<=[.?!:])\s+',text.strip()); out=[]
    for s in sents:
        if len(s)<=maxc: out.append(s); continue
        parts=re.split(r'(?<=,)\s+',s); cur=''
        for p in parts:
            if cur and len(cur)+len(p)+1>maxc: out.append(cur); cur=p
            else: cur=(cur+' '+p).strip()
        if cur: out.append(cur)
    # merge tiny pieces
    m=[]
    for c in out:
        if m and len(c)<18 and len(m[-1])+len(c)<=maxc+10: m[-1]+=' '+c
        else: m.append(c)
    return m
sc=open(f'{EP}/scenes.md',encoding='utf8').read()
sc=sc[sc.index('**S01'):sc.index('## Credit line')]
lines={}
lines['S01 Linh']=re.search(r'\*\*S01[^\n]*\n([^\n]+)',sc).group(1).strip()
for m in re.finditer(r'\*\*T(\d+)\*\* — Linh: ([^\n]+)\nKhoa: ([^\n]+)',sc):
    lines[f'T{m.group(1)} Linh']=m.group(2).strip(); lines[f'T{m.group(1)} Khoa']=m.group(3).strip()
lines['S14 Linh']=re.search(r'\*\*S14[^\n]*\n([^\n]+)',sc).group(1).strip()
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f"{h}:{m:02d}:{s:05.2f}"
fs=max(18,round(H*0.052))
ass=f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Linh,DejaVu Sans,{fs},&H00FFFFFF,&H00FFFFFF,&H00201810,&H80000000,-1,0,0,0,100,100,0,0,1,2.2,0.8,2,{int(W*0.08)},{int(W*0.08)},{int(H*0.06)},1
Style: Khoa,DejaVu Sans,{fs},&H0066D4FF,&H0066D4FF,&H00201810,&H80000000,-1,0,0,0,100,100,0,0,1,2.2,0.8,2,{int(W*0.08)},{int(W*0.08)},{int(H*0.06)},1

[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
for t in tm:
    key=t['turn']; text=lines[key]; style='Khoa' if 'Khoa' in key else 'Linh'
    cs=chunks(text); tot=sum(len(c) for c in cs); st=LEAD+t['start']; end=st+t['dur']-0.05; cur=st
    MINC=int(1.4/((end-st)/tot)) if tot else 0
    mm=[]
    for c in cs:
        if mm and (len(mm[-1])<MINC or len(c)<MINC) and len(mm[-1])+len(c)<=100: mm[-1]+=' '+c
        else: mm.append(c)
    cs=mm
    for c in cs:
        d=(end-st)*len(c)/tot
        ass+=f"Dialogue: 0,{ts(cur)},{ts(cur+d)},{style},,0,0,0,,{c}\n"; cur+=d
open(f'{HERE}/captions.ass','w',encoding='utf8').write(ass)
# audio: voice (delayed) + soft pad
pad=(f"aevalsrc='0.5*sin(2*PI*110*t)+0.35*sin(2*PI*164.81*t)+0.3*sin(2*PI*220*t)+0.25*sin(2*PI*261.63*t)*(0.6+0.4*sin(2*PI*0.08*t))':s=44100:d={total:.2f},"
     f"lowpass=f=900,volume=0.05,afade=t=in:d=3,afade=t=out:st={total-6:.2f}:d=6[pad]")
filt.append(pad)
filt.append(f"[{n}:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={total:.2f}[vo]")
filt.append(f"[vo][pad]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=9[aout]")
cmd=['ffmpeg','-y','-hide_banner','-loglevel','error']+inputs+['-i',f'{EP}/audio/voice-full.mp3','-filter_complex',';'.join(filt),
 '-map','[vout]','-map','[aout]','-t',f'{total:.2f}','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{HERE}/{OUT}']
print('total',round(total,1),'s'); subprocess.run(cmd,check=True,cwd=HERE)
print('ok',OUT)
