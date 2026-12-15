import sys, subprocess, numpy as np
f=sys.argv[1]; w,h=480,270 if 'x16' not in f else (270,480)
if '9x16' in f: w,h=270,480
p=subprocess.Popen(["ffmpeg","-v","error","-i",f,"-vf",f"fps=4,scale={w}:{h}","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE)
i=0; hits=[]
while True:
    b=p.stdout.read(w*h*3)
    if len(b)<w*h*3: break
    a=np.frombuffer(b,np.uint8).reshape(h,w,3).astype(int)
    m=(a[...,0]>215)&(a[...,1]>95)&(a[...,1]<160)&(a[...,2]<80)
    fr=m.mean()
    if fr>0.004: hits.append((i/4,round(fr*100,2)))
    i+=1
print(f, len(hits)); print(hits[:60])
