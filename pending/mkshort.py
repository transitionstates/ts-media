import subprocess, sys, numpy as np
f,S,E,out,l1,l2=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4],sys.argv[5],sys.argv[6]
D=E-S
raw=subprocess.check_output(['ffmpeg','-v','error','-ss',str(S),'-t',str(D),'-i',f,'-vf','fps=5,scale=480:270,format=gray','-f','rawvideo','-'])
a=np.frombuffer(raw,np.uint8).reshape(-1,270,480)[:,40:,:]
n=(a>60).sum((1,2)); i=int(np.argmax(n>=0.3*n.max())); T=i/5
A='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'; I='/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf'
subprocess.check_call(['ffmpeg','-v','error','-y','-ss',str(S+T),'-i',f,'-frames:v','1','-vf','scale=1080:608','/tmp/fz.png'])
esc=lambda s:s.replace(':','\\:').replace("'","\u2019")
fc=(f"color=c=0x06050a:s=1080x1920:r=30:d={D}[bg];[0:v]scale=1080:608,setsar=1[v];[bg][v]overlay=0:560[b1];"
    f"[b1][1:v]overlay=0:560:enable='lt(t,{T})':shortest=1[b2];"
    f"[b2]drawtext=fontfile={I}:text='OCR A LEVEL CHEMISTRY · 2.1.4':fontsize=40:fontcolor=0xa08cff:x=(w-tw)/2:y=130,"
    f"drawtext=fontfile={A}:text='{esc(l1)}':fontsize=92:fontcolor=white:x=(w-tw)/2:y=250,"
    f"drawtext=fontfile={A}:text='{esc(l2)}':fontsize=92:fontcolor=0xff2e88:x=(w-tw)/2:y=360,"
    f"drawtext=fontfile={I}:text='Full video on the channel':fontsize=44:fontcolor=white:x=(w-tw)/2:y=1300[vo];"
    f"[0:a]afade=t=in:d=0.1,afade=t=out:st={D-0.3}:d=0.3[ao]")
subprocess.check_call(['ffmpeg','-v','error','-y','-ss',str(S),'-t',str(D),'-i',f,'-loop','1','-i','/tmp/fz.png','-filter_complex',fc,'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(D),out])
print(out,'freeze',T,'dur',D)
