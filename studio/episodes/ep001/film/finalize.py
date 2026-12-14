#!/usr/bin/env python3
"""Make the final wide 1080p and the 9:16 version from base-1080p-nocap.mp4 and captions.ass (1920x1080 layout)."""
import re, json, subprocess, os
H=os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
S='/tmp/claude-0/s/871315483201/scratchpad'
def run(c): subprocess.run(c,check=True)
# 1) two-pass loudnorm to -14 LUFS, true peak -1.5
run(['ffmpeg','-y','-loglevel','error','-i','base-1080p-nocap.mp4','-vn','-c:a','pcm_s16le',f'{S}/base.wav'])
p=subprocess.run(['ffmpeg','-hide_banner','-nostats','-i',f'{S}/base.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
m=json.loads(p[p.rindex('{'):p.rindex('}')+1])
af=(f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
run(['ffmpeg','-y','-loglevel','error','-i',f'{S}/base.wav','-af',af,'-ar','48000','-c:a','aac','-b:a','192k',f'{S}/master.m4a'])
# 2) wide 1080p with captions
run(['ffmpeg','-y','-loglevel','error','-i','base-1080p-nocap.mp4','-i',f'{S}/master.m4a','-map','0:v','-map','1:a','-vf','ass=captions.ass',
     '-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','ep001-wide-1080p.mp4'])
# 3) vertical 1080x1920: blurred background, picture in the middle, captions below
a=open('captions.ass',encoding='utf8').read()
ev=a[a.index('[Events]'):]
hdr=f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Linh,DejaVu Sans,52,&H00FFFFFF,&H00FFFFFF,&H00201810,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,8,70,70,1210,1
Style: Khoa,DejaVu Sans,52,&H0066D4FF,&H0066D4FF,&H00201810,&H80000000,-1,0,0,0,100,100,0,0,1,3,1,8,70,70,1210,1

"""
open('captions-9x16.ass','w',encoding='utf8').write(hdr+ev)
fc=("[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5,eq=brightness=-0.12[bg];"
    "[b]scale=1080:-2[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2-120,ass=captions-9x16.ass[v]")
run(['ffmpeg','-y','-loglevel','error','-i','base-1080p-nocap.mp4','-i',f'{S}/master.m4a','-filter_complex',fc,'-map','[v]','-map','1:a',
     '-c:v','libx264','-preset','medium','-crf','21','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart','ep001-tiktok-9x16.mp4'])
print('final ok')
