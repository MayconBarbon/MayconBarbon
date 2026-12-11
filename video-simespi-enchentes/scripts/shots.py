"""Renderiza cada plano da EDL para 1080x1920 SDR (tonemap HLG, crop/zoom, grade, câmera lenta)."""
import os, sys, subprocess, json
from concurrent.futures import ThreadPoolExecutor
S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
from edl import SHOTS
SRC, OUT = f"{S}/src", f"{S}/shots"; os.makedirs(OUT, exist_ok=True)
TM = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
      "zscale=t=bt709:m=bt709:r=tv,format=yuv420p")
GRADE = {
    "std": "eq=contrast=1.05:saturation=1.08:gamma=1.02,colorbalance=rs=0.02:bs=-0.02:rm=0.015:bm=-0.015,curves=master='0/0 0.25/0.235 0.75/0.77 1/1'",
    "int": "eq=contrast=1.04:saturation=1.03:gamma=1.03,colorbalance=rs=0.015:bs=-0.015,curves=master='0/0 0.25/0.24 0.75/0.765 1/1'",
    "open": "eq=contrast=1.12:saturation=0.45:brightness=-0.06:gamma=0.95,colorbalance=bs=0.04:bm=0.03:bh=0.02,vignette=PI/4.5",
}
def render(i, sh):
    t0, dur, name, inp, spd, z, cx, cy, grade = sh
    out = f"{OUT}/s{i:02d}.mp4"
    if name == "CARD": return out
    if name == "OPEN":
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=0x07202a:s=1080x1920:r=30:d={dur}", "-c:v", "libx264", "-crf", "14",
                        "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out], check=True); return out
    src = f"{SRC}/{name}.MOV"
    o = subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-show_entries","stream=width,height","-of","csv=p=0",src]).decode().strip().split(",")
    sw, shh = sorted([int(o[0]), int(o[1])])   # fontes verticais (rotação -90)
    cw, ch = int(sw / z) // 2 * 2, int(shh / z) // 2 * 2
    x = int(min(max(cx * sw - cw / 2, 0), sw - cw)); y = int(min(max(cy * shh - ch / 2, 0), shh - ch))
    span = dur * spd + 0.15
    vf = [TM, f"crop={cw}:{ch}:{x}:{y}", "scale=1080:1920:flags=lanczos", GRADE[grade]]
    if spd < 1:
        vf += [f"setpts=PTS/{spd}", "minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1"]
    vf += ["fps=30", "format=yuv420p"]
    cmd = ["ffmpeg", "-v", "error", "-y", "-ss", f"{inp:.3f}", "-t", f"{span:.3f}", "-i", src, "-vf", ",".join(vf),
           "-t", f"{dur:.4f}", "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", "30",
           "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", out]
    subprocess.run(cmd, check=True)
    return out

if __name__ == "__main__":
    only = set(int(a) for a in sys.argv[1:]) if len(sys.argv) > 1 else None
    with ThreadPoolExecutor(4) as ex:
        futs = [ex.submit(render, i, sh) for i, sh in enumerate(SHOTS) if only is None or i in only]
        for f in futs: print(f.result(), flush=True)
