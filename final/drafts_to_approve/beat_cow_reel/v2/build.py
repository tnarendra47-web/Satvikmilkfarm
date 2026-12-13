"""Cow vs Buffalo split-screen reel, cut to the reference reel's beats (our own footage only)."""
import subprocess, os
U = "/root/.claude/uploads/51a259ad-bcec-5f33-8406-91ccad803c37/"
C = {k: U + v for k, v in {
 "red": "12bb95ce-VIDEO-2026-12-04-15-10-28.mp4", "buf": "15b47052-VIDEO-2026-12-04-15-10-09.mp4",
 "hf1": "2ae93478-VIDEO-2026-12-04-15-10-14.mp4", "hf2": "3fd2c4a1-VIDEO-2026-12-04-15-10-25.mp4",
 "blk": "456e0bfc-VIDEO-2026-12-04-15-10-28.mp4", "hf3": "663ab157-VIDEO-2026-12-04-15-10-26.mp4",
 "hook": "8f0d94b0-VIDEO-2026-12-04-15-10-27.mp4", "wcalf": "cfb95874-VIDEO-2026-12-04-15-10-29.mp4",
 "bcalf": "f524b26e-VIDEO-2026-12-04-15-10-24.mp4", "bufcalf": "f5679b84-VIDEO-2026-12-04-15-10-28.mp4",
 "pcalf": "f991e302-VIDEO-2026-12-04-15-10-10.mp4", "hf4": "fa33f112-VIDEO-2026-12-04-15-10-24.mp4",
 "bufcalves": "fa9d3170-VIDEO-2026-12-04-15-10-28.mp4"}.items()}
T = [0, 1.6, 2.2, 2.8, 3.2, 3.5, 4.1, 4.65, 5.05, 5.37, 5.67, 6.0, 6.27, 6.57, 7.05]
# per split segment: (cow clip, cow start, buffalo clip, buffalo start, move, hflip_buffalo)
S = [("hf1",0.5,"buf",0.3,"in",0), ("red",1.0,"bufcalf",0.5,"panR",0), ("hf4",2.5,"bufcalves",0.6,"in",0),
     ("hf3",1.2,"buf",2.2,"panL",1), ("hf4",0.6,"bufcalf",2.0,"in",0), ("wcalf",1.0,"bufcalves",2.4,"whip",1),
     ("hf2",1.5,"buf",4.0,"whip",0), ("bcalf",1.0,"bufcalf",3.4,"panR",1), ("pcalf",1.0,"bufcalves",4.0,"in",0),
     ("hf1",3.0,"buf",5.2,"panL",0), ("red",4.0,"bufcalf",0.2,"in",1), ("hook",3.5,"bufcalves",1.2,"panR",0),
     ("hf2",3.6,"buf",1.2,"in",0)]
W, H, FPS = 1080, 640, 30
def panel(src, ss, dur, move, flip, out):
    n = max(2, round(dur * FPS))
    zs = {"in": f"1.0+0.14*on/{n}", "whip": f"1.35-0.33*on/{n}", "panR": "1.12", "panL": "1.12"}[move]
    xs = {"panR": f"(iw-iw/zoom)*on/{n}", "panL": f"(iw-iw/zoom)*(1-on/{n})"}.get(move, "(iw-iw/zoom)/2")
    pre = "hflip," if flip else ""
    blur = f",gblur=sigma=26:steps=2:enable='lt(t,0.12)'" if move == "whip" else ""
    vf = (f"{pre}scale={W}:-2:flags=lanczos,crop={W}:{H*1.0:.0f}*1.6:0:(ih-{H}*1.6)/2,scale={W}:{H}:flags=lanczos,"
          f"zoompan=z='{zs}':x='{xs}':y='(ih-ih/zoom)/2':d=1:s={W}x{H}:fps={FPS},unsharp=5:5:0.6{blur},setsar=1")
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(ss),"-i",src,"-t",f"{dur:.3f}","-vf",vf,"-an","-r",str(FPS),
                    "-c:v","libx264","-crf","16","-pix_fmt","yuv420p",out], check=True)
os.makedirs("seg", exist_ok=True)
# hook: handheld push-in on the frontal cow, full frame
hd = T[1] - T[0]
subprocess.run(["ffmpeg","-v","error","-y","-ss","0.3","-i",C["hook"],"-t",f"{hd}","-vf",
  f"scale=1080:1920:flags=lanczos,zoompan=z='1.08+0.18*on/{round(hd*FPS)}':x='(iw-iw/zoom)/2+12*sin(on/4)':y='(ih-ih/zoom)/2+10*cos(on/5)':d=1:s=1080x1920:fps=30,"
  "rotate='0.012*sin(2*PI*t*1.3)':fillcolor=black,unsharp=5:5:0.6,setsar=1","-an","-c:v","libx264","-crf","16","-pix_fmt","yuv420p","seg/s00.mp4"], check=True)
for i, (c, cs, b, bs, mv, fl) in enumerate(S):
    d = T[i+2] - T[i+1]
    panel(C[c], cs, d, mv, 0, f"seg/a{i:02d}.mp4"); panel(C[b], bs, d, mv if mv != "panR" else "panL", fl, f"seg/b{i:02d}.mp4")
    ov = "ov_end.png" if i == len(S) - 1 else "ov_split.png"
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"seg/a{i:02d}.mp4","-i",f"seg/b{i:02d}.mp4","-i",ov,"-filter_complex",
      "color=c=0x393045:s=1080x1920:r=30[bg];[bg][0:v]overlay=0:160:shortest=1[x];[x][1:v]overlay=0:820:shortest=1[y];[y][2:v]overlay=0:0,format=yuv420p",
      "-t",f"{d:.3f}","-c:v","libx264","-crf","16",f"seg/s{i+1:02d}.mp4"], check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","seg/s00.mp4","-i","ov_hook.png","-filter_complex","[0:v][1:v]overlay=0:0:enable='gte(t,0.15)',format=yuv420p",
  "-c:v","libx264","-crf","16","seg/s00o.mp4"], check=True)
open("seg/list.txt","w").write("file 's00o.mp4'\n" + "".join(f"file 's{i+1:02d}.mp4'\n" for i in range(len(S))))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","seg/list.txt","-c","copy","seg/video.mp4"], check=True)
subprocess.run(["ffmpeg","-v","error","-y","-i","seg/video.mp4","-i","../ref/ref_audio.wav","-filter_complex",
  "[1:a]afade=t=out:st=6.25:d=0.8,loudnorm=I=-14:TP=-1.5:LRA=11[a]","-map","0:v","-map","[a]","-t","7.05",
  "-c:v","libx264","-crf","18","-preset","slow","-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart","cow_vs_buffalo_reel.mp4"], check=True)
print("done")
