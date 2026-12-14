"""Satvik dial reel: keypad circles fill with our products on the reference reel's beats, call, zoom-blur, product slides.
Timing measured from the reference reel (ref/ref.mp4); its audio is kept (ref/ref_audio.wav)."""
import subprocess
from PIL import Image
D = "/home/user/satvikmilkfarm/final/drafts_to_approve/circle_reel"
W, H, FPS, DUR = 1080, 1920, 30, 10.10
REVEAL = [0.17, 0.33, 0.57, 0.80, 1.03, 1.27, 1.50, 1.73, 2.60, 3.20]
PRESS, BLUR0, BLUR1 = 3.42, 3.63, 3.90
SLIDES = [3.90, 4.47, 5.07, 5.70, 6.30, 6.93, 7.53, 8.13, 8.77, 9.30]
ORDER = "1234567890"
L = lambda n: Image.open(f"{D}/frames/{n}.png").convert("RGB")
keys = [L(f"key_{n}") for n in range(11)]
press, slides = L("key_press"), [L(f"slide_{k}") for k in ORDER]

def zoom(im, z):
    w, h = round(W / z), round(H / z)
    return im.crop(((W - w) // 2, (H - h) // 2, (W - w) // 2 + w, (H - h) // 2 + h)).resize((W, H), Image.BICUBIC)

def frame(t):
    if t < PRESS:
        n = sum(t >= r for r in REVEAL); im = keys[n]
        if n and t - REVEAL[n - 1] < 0.1:          # small punch-in on each beat
            im = zoom(im, 1 + 0.015 * (1 - (t - REVEAL[n - 1]) / 0.1))
        return im
    if t < BLUR0: return press
    if t < BLUR1:                                    # zoom blur into the keypad, like the reference
        p = (t - BLUR0) / (BLUR1 - BLUR0)
        subs = [zoom(press, 1 + 2.6 * min(1, p + i * 0.012) ** 2) for i in range(14)]
        acc = subs[0]
        for i, s in enumerate(subs[1:], 2): acc = Image.blend(acc, s, 1 / i)
        return Image.blend(acc, Image.new("RGB", (W, H), "#FBFAF7"), max(0, p - 0.6) * 1.5)
    i = sum(t >= s for s in SLIDES) - 1
    t0, t1 = SLIDES[i], (SLIDES[i + 1] if i + 1 < len(SLIDES) else DUR)
    return zoom(slides[i], 1.0 + 0.045 * (t - t0) / (t1 - t0))

enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", f"{D}/video_noaudio.mp4"],
                       stdin=subprocess.PIPE)
for f in range(round(DUR * FPS)): enc.stdin.write(frame(f / FPS).tobytes())
enc.stdin.close(); enc.wait()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{D}/video_noaudio.mp4", "-i", f"{D}/ref/ref_audio.wav",
                "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                "-shortest", "-movflags", "+faststart", f"{D}/satvik_dial_reel.mp4"], check=True)
frame(5.2).save(f"{D}/cover.jpg", quality=92)
print("done")
