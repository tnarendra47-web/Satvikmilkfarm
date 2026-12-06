import sys, re
p = sys.argv[1]; s = open(p).read()
def rep(a, b, count=1):
    global s
    assert a in s, (p, a[:60]); s = s.replace(a, b) if count == 0 else s.replace(a, b, count)
# fonts in helpers
rep("ctx.font = `${o.w || 600} ${o.size || 44}px Caveat`", "ctx.font = `${o.w || 500} ${Math.round((o.size || 44) * .74)}px Poppins`")
rep("ctx.font = `${o.it === false ? '' : 'italic '}${o.w || 500} ${size}px \"Cormorant Garamond\"`", "ctx.font = `${o.it === false ? (o.w || 600) : 600} ${Math.round(size * .8)}px Poppins`")
rep("ctx.font = `500 ${size}px \"IBM Plex Mono\"`; ctx.letterSpacing = `${Math.round(size * .14)}px`", "ctx.font = `600 ${size}px Poppins`; ctx.letterSpacing = `${Math.round(size * .1)}px`")
# background: themed frame, content scaled into the card
s = re.sub(r"function scene\(t\) \{\n  ctx\.drawImage\(PAPER_IMG, 0, 0\);", "function scene(t) {\n  ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(PAPER_IMG, 0, 0);\n  ctx.setTransform(SK, 0, 0, SK, 540 * (1 - SK), 985 - 925 * SK);", s)
s = re.sub(r"\n  mono\('ASLI YA NAKLI\?  ·  DAY \d / 30'.*\n  T\('head'.*", "", s)
rep("ctx.clip(); ctx.drawImage(PAPER_IMG, 0, 0); ctx.restore();", "ctx.clip(); ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.drawImage(PAPER_IMG, 0, 0); ctx.restore();")
s = re.sub(r"serif\('in your milk\?', W / 2, 455, 104, seg\(t, \.7, 1\.5\)\);", "serif('in your milk?', W / 2, 455, 104, seg(t, .7, 1.5), { col: GOLD2, a: 1 });", s)
rep("const load = ", "const SK = .9, GOLD2 = '#AC8E5C';\nconst load = ")
# end card "Comment A or B", laid out by measuring
s = re.sub(r"    ctx\.save\(\); ctx\.globalAlpha = cf; ctx\.font = '700 104px Caveat';.*?\n.*?\n    st\('A'.*?\n",
"""    ctx.save(); ctx.globalAlpha = cf; ctx.font = '700 80px Poppins'; ctx.textAlign = 'left'; ctx.textBaseline = 'middle';
    const wC = ctx.measureText('Comment ').width, wA = ctx.measureText('A').width, wB = ctx.measureText('B').width; ctx.font = '500 52px Poppins'; const wO = ctx.measureText(' or ').width;
    let x0 = W / 2 - (wC + wA + wO + wB) / 2; ctx.font = '700 80px Poppins'; ctx.fillStyle = rgba(PL2, .95); ctx.fillText('Comment', x0, 770);
    const st = (ch, x, t0) => { const s = 1.25 - .25 * eo(seg(t, t0, t0 + .25)), a = ss(seg(t, t0, t0 + .15)); if (a <= 0) return; ctx.save(); ctx.translate(x, 770); ctx.scale(s, s); ctx.globalAlpha = cf * a; ctx.textAlign = 'center'; ctx.fillStyle = GOLD; ctx.fillText(ch, 0, 0); ctx.restore(); };
    st('A', x0 + wC + wA / 2, 22.9); ctx.fillStyle = rgba(PL2, .95); ctx.font = '500 52px Poppins'; ctx.fillText(' or ', x0 + wC + wA, 774); ctx.font = '700 80px Poppins'; st('B', x0 + wC + wA + wO + wB / 2, 23.2);
""", s, flags=re.S)
rep("ctx.font = 'italic 500 40px \"Cormorant Garamond\"'", "ctx.font = '500 32px Poppins'")
# post 1080x1350: themed post frame + the race result + the ask
s = re.sub(r"  px\.drawImage\(PAPER_IMG, 0, 0, 1080, 1350, 0, 0, 1080, 1350\);.*?px\.restore\(\);\n",
"""  px.drawImage(POST_BG, 0, 0);
  px.drawImage(cv, 120, 395, 840, 985, 212, 312, 840 * .78, 985 * .78);
  px.save(); px.textAlign = 'left'; px.textBaseline = 'middle';
  px.font = '700 44px Poppins'; const a1 = px.measureText('Try it tonight. Comment ').width, aA = px.measureText('A').width, aB = px.measureText('B').width;
  px.font = '500 30px Poppins'; const aO = px.measureText(' or ').width; let x0 = 540 - (a1 + aA + aO + aB) / 2;
  px.font = '700 44px Poppins'; px.fillStyle = rgba(PL2, .95); px.fillText('Try it tonight. Comment ', x0, 1112);
  px.fillStyle = GOLD; px.fillText('A', x0 + a1, 1112); px.fillText('B', x0 + a1 + aA + aO, 1112);
  px.font = '500 30px Poppins'; px.fillStyle = rgba(PL2, .95); px.fillText(' or ', x0 + a1 + aA, 1115);
  px.font = '400 21px Poppins'; px.textAlign = 'center'; px.fillStyle = rgba(INK, .8); px.fillText('A home test is a first check; only a lab confirms.  ·  FSSAI DART', 540, 1158);
  px.restore();
""", s, flags=re.S)
# font loading + images
s = re.sub(r"  await document\.fonts\.load\('italic 500 100px \"Cormorant Garamond\"'\);.*?\n.*?IBM Plex Mono\"'\);\n",
"  for (const w of [400, 500, 600, 700, 800]) await document.fonts.load(`${w} 40px Poppins`);\n", s, flags=re.S)
rep("PAPER_IMG = await load('paper.jpg');", "PAPER_IMG = await load('bg_reel.png'); POST_BG = await load('bg_post.png');")
rep("let PAPER_IMG,", "let POST_BG, PAPER_IMG,")
for bad in ['Caveat', 'Cormorant', 'Plex']:
    assert bad not in s, (p, bad, [l for l in s.split('\n') if bad in l])
open(p, 'w').write(s); print('patched', p)
