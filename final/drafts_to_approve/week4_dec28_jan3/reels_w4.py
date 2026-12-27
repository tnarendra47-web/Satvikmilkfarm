"""Week 4 reels from the owner's real farm clips (4 Dec 2026): text overlays + end card, native farm audio, 1080x1920 30fps."""
import pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
HERE = pathlib.Path(__file__).parent
UP = pathlib.Path("/root/.claude/uploads/51a259ad-bcec-5f33-8406-91ccad803c37")
OUTD = HERE / "out" / "reels_w4"; OUTD.mkdir(parents=True, exist_ok=True)
F = lambda w, s: ImageFont.truetype(str(HERE / "fonts_ttf" / f"Poppins-{w}.ttf"), s)
PLUM, PLUM2, GOLD, IVORY = (57, 48, 69), (80, 67, 96), (201, 162, 75), (251, 246, 234)
W, H, SEG = 1080, 1920, 2.8

def clip(pfx): return next(UP.glob(pfx + "*.mp4"))

def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    return lines + [cur]

def pill(text, sub=None, y=170):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f, fs = F("ExtraBold", 74), F("SemiBold", 42)
    L = wrap(d, text, f, 860); lh = 92
    sl = wrap(d, sub, fs, 860) if sub else []
    h = len(L) * lh + (len(sl) * 56 + 16 if sl else 0) + 70
    d.rounded_rectangle((70, y, W - 70, y + h), 44, fill=PLUM + (235,), outline=GOLD, width=6)
    yy = y + 34
    for l in L:
        d.text((W / 2, yy), l, font=f, fill=IVORY, anchor="ma"); yy += lh
    yy += 16
    for l in sl:
        d.text((W / 2, yy), l, font=fs, fill=GOLD, anchor="ma"); yy += 56
    logo = Image.open(HERE / "logo_on_dark.png").convert("RGBA"); logo.thumbnail((230, 230))
    im.alpha_composite(logo, ((W - logo.width) // 2, H - logo.height - 120))
    return im

def badge(n, label=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((W / 2 - 95, 1180, W / 2 + 95, 1370), fill=GOLD + (255,), outline=IVORY, width=8)
    d.text((W / 2, 1275), str(n), font=F("ExtraBold", 120), fill=PLUM, anchor="mm")
    if label:
        f = F("Bold", 50); tw = d.textlength(label, font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 40, 1400, W / 2 + tw / 2 + 40, 1490), 40, fill=PLUM + (230,))
        d.text((W / 2, 1445), label, font=f, fill=IVORY, anchor="mm")
    return im

def both(a, b):
    a = a.copy(); a.alpha_composite(b); return a

def endcard(title, line, path):
    im = Image.new("RGB", (W, H), IVORY); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 26), fill=GOLD); d.rectangle((0, H - 26, W, H), fill=GOLD)
    logo = Image.open(HERE / "logo.png").convert("RGBA"); logo.thumbnail((520, 520))
    im.paste(logo, ((W - logo.width) // 2, 360), logo)
    y = 360 + logo.height + 90
    for l in wrap(d, title, F("ExtraBold", 84), 920):
        d.text((W / 2, y), l, font=F("ExtraBold", 84), fill=PLUM, anchor="ma"); y += 104
    y += 30
    for l in wrap(d, line, F("SemiBold", 48), 900):
        d.text((W / 2, y), l, font=F("SemiBold", 48), fill=GOLD, anchor="ma"); y += 64
    d.text((W / 2, H - 300), "satvikmilkfarm.com", font=F("Bold", 52), fill=PLUM, anchor="ma")
    d.text((W / 2, H - 220), "WhatsApp 82007 18103", font=F("Bold", 52), fill=PLUM2, anchor="ma")
    im.save(path)

def build(name, clips, overlays, end_title, end_line):
    tmp = OUTD / name; tmp.mkdir(exist_ok=True)
    parts = []
    for i, (pfx, ov) in enumerate(zip(clips, overlays)):
        ovp = tmp / f"ov{i}.png"; ov.save(ovp)
        out = tmp / f"p{i}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "0.3", "-t", str(SEG), "-i", str(clip(pfx)), "-i", str(ovp),
            "-filter_complex", f"[0:v]scale={W}:{H}:flags=lanczos,setsar=1,fps=30,fade=t=in:st=0:d=0.25[v];[v][1:v]overlay=0:0[o]",
            "-map", "[o]", "-map", "0:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-ar", "48000", "-ac", "2", str(out)], check=True)
        parts.append(out)
    ec = tmp / "end.png"; endcard(end_title, end_line, ec)
    out = tmp / "pend.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-t", "3.2", "-i", str(ec), "-f", "lavfi", "-t", "3.2", "-i", "anullsrc=r=48000:cl=stereo",
        "-vf", "fps=30,format=yuv420p,fade=t=in:st=0:d=0.3", "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-shortest", str(out)], check=True)
    parts.append(out)
    lst = tmp / "list.txt"; lst.write_text("".join(f"file '{p}'\n" for p in parts))
    cat = tmp / "cat.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(cat)], check=True)
    final = HERE.parent / "reels" / f"w4_{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(cat), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "160k",
        "-movflags", "+faststart", str(final)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.2", "-i", str(final), "-frames:v", "1", "-q:v", "2", str(final.with_name(final.stem + "_cover.jpg"))], check=True)
    print(final)

if __name__ == "__main__":
    which = sys.argv[1:] or ["herd", "newyear", "calves"]
    if "herd" in which:
        build("d24_1900_reel_herd", ["2ae93478", "456e0bfc", "15b47052", "8f0d94b0"],
              [both(pill("Can you spot the buffalo?", "Breakfast time at our farm"), badge(1)), badge(2), badge(3), badge(4)],
              "Spot the buffalo?", "Comment 1, 2, 3 or 4")
    if "newyear" in which:
        build("d25_1900_reel_newyear", ["12bb95ce", "3fd2c4a1", "663ab157", "fa33f112"],
              [pill("Our herd has a message for you"), pill("Thank you for 2026"), pill("See you in 2027"), pill("Happy New Year!")],
              "Happy New Year 2027", "From our herd and our team in Kumbhariya, Pardi")
    if "calves" in which:
        build("d28_1300_reel_calves", ["cfb95874", "f524b26e", "f991e302", "fa9d3170"],
              [both(pill("Which calf is the cutest?", "Meet our calves"), badge(1)), badge(2), badge(3), badge(4)],
              "Which calf won?", "Comment 1, 2, 3 or 4")
