"""Batch 2 frame definitions. Writes out/html/<id>.html plus out/frames.json for render.js."""
import json, os
B = os.path.dirname(os.path.abspath(__file__))
FS = f"file://{B}/node_modules/@fontsource"
A = f"file://{B}/assets"
os.makedirs(f"{B}/out/html", exist_ok=True)

CREAM, NAVY, PLUM, GREEN = "#F5F2EB", "#1D2B45", "#3E2340", "#213D30"
GOLD, GOLDL, INK = "#9C7B3E", "#C8A464", "#1F2430"

CSS = f"""
@font-face{{font-family:Italiana;src:url({FS}/italiana/files/italiana-latin-400-normal.woff2)}}
@font-face{{font-family:Mont;font-weight:400;src:url({FS}/montserrat/files/montserrat-latin-400-normal.woff2)}}
@font-face{{font-family:Mont;font-weight:500;src:url({FS}/montserrat/files/montserrat-latin-500-normal.woff2)}}
@font-face{{font-family:Mont;font-weight:600;src:url({FS}/montserrat/files/montserrat-latin-600-normal.woff2)}}
@font-face{{font-family:Mont;font-weight:700;src:url({FS}/montserrat/files/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:Fred;font-weight:500;src:url({FS}/fredoka/files/fredoka-latin-500-normal.woff2)}}
@font-face{{font-family:Fred;font-weight:600;src:url({FS}/fredoka/files/fredoka-latin-600-normal.woff2)}}
@font-face{{font-family:Fred;font-weight:700;src:url({FS}/fredoka/files/fredoka-latin-700-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:var(--w);height:var(--h);overflow:hidden;font-family:Mont;color:{INK};
 display:flex;flex-direction:column;align-items:center;text-align:center;position:relative}}
.eb{{font:700 26px Mont;letter-spacing:.2em;text-transform:uppercase;color:{GOLD}}}
.dark .eb{{color:{GOLDL}}}
.h{{font-family:Italiana;font-size:92px;line-height:1.08;color:{NAVY};font-weight:400}}
.dark .h{{color:#F3EEE2}}
.p{{font:500 36px/1.45 Mont}}
.dark .p{{color:#EDE7DA}}
.b{{font-weight:600;color:{NAVY}}}
.dark .b{{color:#fff}}
.sig{{position:absolute;bottom:var(--sb);left:0;right:0;font:600 22px Mont;letter-spacing:.32em;color:{GOLD}}}
.dark .sig{{color:{GOLDL}}}
.frame{{position:absolute;inset:22px;border:2px solid {GOLDL};pointer-events:none}}
.rule{{width:90px;height:3px;background:{GOLDL};margin:44px auto}}
.cover{{width:var(--cw);aspect-ratio:290/375;position:relative;box-shadow:0 18px 30px rgba(0,0,0,.28);
 display:flex;flex-direction:column;justify-content:center;align-items:center;color:#F3EEE2}}
.cover:before{{content:"";position:absolute;inset:4.5%;border:1px solid rgba(200,164,100,.35)}}
.cover .y{{font-family:Italiana;color:{GOLDL};font-size:calc(var(--cw)*.045);letter-spacing:.1em}}
.cover .t{{font-family:Italiana;font-size:calc(var(--cw)*.13);line-height:1.02;margin:.25em 0 .4em}}
.cover .s{{font:700 calc(var(--cw)*.028) Mont;letter-spacing:.08em;border-top:1px solid {GOLDL};padding-top:.9em;line-height:1.5}}
.row{{display:flex;gap:40px;justify-content:center}}
.num{{font-family:Italiana;font-size:230px;line-height:1;color:{GOLD}}}
.dark .num{{color:{GOLDL}}}
.page{{box-shadow:0 14px 34px rgba(0,0,0,.18);border-radius:4px}}
.kid{{font-family:Fred}}
.kid .kh{{font:700 88px/1.05 Fred;color:#fff;background:#2F5D8C;padding:26px 40px;border-radius:28px;display:inline-block}}
.kid .kp{{font:500 40px/1.4 Fred;color:#2B2B2B}}
.pill{{display:inline-block;background:#F26B5B;color:#fff;font:700 46px Fred;padding:16px 44px;border-radius:60px}}
.chip{{font:600 40px Fred;padding:14px 34px;border-radius:40px;background:#fff;color:#2F5D8C;display:inline-block;margin:10px}}
.word{{font-family:Italiana;font-size:76px;color:{NAVY};padding:18px 10px}}
"""

def cover(color, cw, year="2027", sub="REAL ESTATE BUSINESS<br>PLANNING GUIDE &amp; PLANNER"):
    return (f'<div class="cover" style="background:{color};--cw:{cw}px"><div class="y">{year}</div>'
            f'<div class="t">The Intentional<br>Agent</div><div class="s">{sub}</div></div>')

def three(cw=290, gap=40):
    return f'<div class="row" style="gap:{gap}px">' + "".join(cover(c, cw) for c in (NAVY, PLUM, GREEN)) + "</div>"

FRAMES = []
def frame(fid, body, w=1080, h=1350, bg=CREAM, dark=False, sig=True, border=False, sb=None):
    sb = sb if sb is not None else (60 if h == 1350 else 90 if h == 1080 else 260)
    import re
    body = re.sub(r'^\s*<div style="height:\d+px"></div>', '', body)
    top, bot = (250, 380) if h == 1920 else (70, 130) if h == 1350 else (60, 120)
    body = (f'<div style="position:absolute;top:{top}px;bottom:{bot}px;left:0;right:0;display:flex;'
            f'flex-direction:column;align-items:center;justify-content:center">{body}</div>')
    html = (f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head>'
            f'<body class="{"dark" if dark else ""}" style="--w:{w}px;--h:{h}px;--sb:{sb}px;background:{bg}">'
            + ('<div class="frame"></div>' if border else "") + body
            + ('<div class="sig">INTENTIONALLY YOURS</div>' if sig else "") + "</body></html>")
    p = f"{B}/out/html/{fid}.html"
    open(p, "w").write(html)
    FRAMES.append({"id": fid, "html": p, "w": w, "h": h})

sp = lambda n: f'<div style="height:{n}px"></div>'

# ---------- Kids carousel covers (1:1, shown before the Shopify product photos) ----------
def kids_cover(fid, bg, banner, eyebrow, title, lines, price):
    frame(fid, f'''<div class="kid" style="padding-top:110px">
      <div class="kp" style="font-weight:600;color:{banner};letter-spacing:.06em;font-size:34px">{eyebrow}</div>{sp(34)}
      <div class="kh" style="background:{banner}">{title}</div>{sp(46)}
      <div class="kp">{lines}</div>{sp(48)}<div class="pill">{price}</div></div>''',
          h=1080, bg=bg, sb=70)

kids_cover("F11_cover", "#DCEBF5", "#2F5D8C", "WINTER BREAK, SORTED",
           "10 winter pages<br>to print tonight",
           "Mittens, sledding, penguins<br>and a snowy village. Ages 4–8.", "Winter Break Bundle · $4.99")
kids_cover("F13_cover", "#DCE8D9", "#3F6B4E", "FOR KIDS, EVERY SUNDAY",
           "A weekly check-in<br>kids fill in themselves",
           "3 styles in one printable:<br>Adventure, Sunshine and Classic.", "$4.99 · instant download")
kids_cover("F16_cover", "#F7DAD6", "#B4423A", "PRINT TONIGHT",
           "Color tomorrow.",
           "10 holiday kindness pages:<br>gingerbread, cocoa, snow globes<br>and more. Ages 4–8.", "Winter Break Bundle · $4.99")
kids_cover("F19_cover", "#FBEFC4", "#C77A12", "FAMILY GOALS NIGHT",
           "My Brave Year",
           "9 coloring pages plus a<br>“My Big Year” goals page.<br>Ages 4–8.", "Winter Break Bundle · $4.99")

# ---------- F12: four numbers carousel (4:5) ----------
frame("F12_1", f'''{sp(190)}<div class="eb">Agents, read this before January</div>{sp(40)}
  <div class="h" style="font-size:118px">The four numbers<br>that decide<br>your 2027.</div>{sp(70)}
  <div class="p">Swipe to find yours. →</div>''', bg=NAVY, dark=True, border=True)
nums = [("1", "Your Net Goal", "What your life plan actually costs,<br>after taxes and your split.", "Start with the life you want,<br>not a number you picked."),
        ("2", "Closings", "Net Goal ÷ your average<br>commission per closing.", "Example: $180,000 ÷ $9,000<br>= 20 closings."),
        ("3", "Appointments", "Closings ÷ your close rate.", "Example: 20 closings at 50%<br>= 40 appointments."),
        ("4", "Conversations a day", "Appointments ÷ your conversion rate,<br>spread across your working days.", "Example: 400 conversations<br>÷ 48 weeks ≈ 2 a day.")]
for i, (n, t, a, ex) in enumerate(nums, 2):
    frame(f"F12_{i}", f'''{sp(170)}<div class="num" style="font:500 190px Mont">{n}</div>{sp(10)}<div class="h">{t}</div>
      <div class="rule"></div><div class="p">{a}</div>{sp(50)}<div class="p b" style="font-size:34px">{ex}</div>''')
frame("F12_6", f'''{sp(150)}<div class="eb">Your numbers, step by step</div>{sp(30)}
  <div class="h">Find yours in<br>The Intentional Agent.</div>{sp(70)}{three(260)}{sp(70)}
  <div class="p">2027 planner in navy, plum or green.<br><span class="b">Link in bio.</span></div>''')

# ---------- F14: Sunday reflection (single, 4:5) ----------
frame("F14", f'''{sp(170)}<div class="eb">Before 2026 closes</div>{sp(36)}
  <div class="h">Three questions<br>for a quiet Sunday.</div><div class="rule"></div>
  <div class="p" style="font-size:42px;line-height:1.6">What am I proud of this year?<br><br>What am I ready to leave behind?<br><br>What do I want more of in 2027?</div>
  {sp(70)}<div class="p" style="font-size:30px;color:{GOLD}">Save this for tonight.</div>''')

# ---------- F15: workbook download (single, 4:5) ----------
frame("F15", f'''{sp(130)}<div class="eb">No shipping. No waiting.</div>{sp(30)}
  <div class="h">Plan your 2027<br>tonight.</div>{sp(40)}
  <img src="{A}/wb_covers.png" style="width:760px">{sp(30)}
  <div class="p">The Business Planning Workbook<br>as a printable download.</div>{sp(24)}
  <div class="p b" style="font-size:40px;color:{GOLDL}">$15 · instant download</div>''', bg=NAVY, dark=True, border=True)

# ---------- F17: resolutions carousel (4:5) ----------
frame("F17_1", f'''{sp(230)}<div class="eb">January goals, February problem</div>{sp(40)}
  <div class="h" style="font-size:112px">Big January goals<br>tend to fade<br>by February.</div>{sp(70)}<div class="p">Here's the fix. →</div>''',
      bg=PLUM, dark=True, border=True)
frame("F17_2", f'''{sp(260)}<div class="h" style="font-size:104px">A goal without<br>a weekly check-in<br>is a wish.</div><div class="rule"></div>
  <div class="p">The goal isn't the problem.<br>Nobody looks at it again.</div>''')
frame("F17_3", f'''{sp(110)}<div class="eb">The fix: a Weekly CEO Meeting</div>{sp(30)}
  <div class="h">30 minutes.<br>Every Sunday.</div>{sp(40)}<img class="page" src="{A}/ceo.png" style="width:960px">{sp(40)}
  <div class="p" style="font-size:32px">Look back. Score your habits. Check every deal.</div>''')
frame("F17_4", f'''{sp(200)}<div class="eb">Then end with three</div>{sp(30)}
  <div class="h">Pick your top three<br>for next week.</div><div class="rule"></div>
  <div class="p">Not ten. Three.<br>Do them, then do it again next Sunday.</div>''')
frame("F17_5", f'''{sp(150)}<div class="eb">Built into every week of 2027</div>{sp(30)}
  <div class="h">The Intentional Agent</div>{sp(70)}{three(260)}{sp(70)}
  <div class="p">52 Weekly CEO Meetings, ready to fill in.<br><span class="b">Link in bio.</span></div>''')

# ---------- F18: what a 10 looks like (single, 4:5) ----------
areas = ["Family", "Health", "Career", "Money", "Adventure", "Giving back"]
grid = "".join(f'<div style="display:flex;justify-content:space-between;align-items:center;width:760px;padding:18px 0;border-bottom:1px solid #D8CDB6">'
               f'<span style="font:500 40px Mont">{a}</span><span style="font:500 34px Mont;color:{GOLD}">___ / 10</span></div>' for a in areas)
frame("F18", f'''{sp(120)}<div class="eb">A slow Sunday exercise</div>{sp(30)}
  <div class="h">What does a 10<br>look like?</div>{sp(50)}{grid}{sp(50)}
  <div class="p" style="font-size:32px">Rate each area today. Then write one line<br>about what a 10 would look like in 2027.</div>''')

# ---------- F20: pick your word (single, 4:5) ----------
words = ["Focus", "Steady", "Bold", "Grow", "Present", "Brave", "Ease", "Build", "Trust"]
wg = '<div style="display:grid;grid-template-columns:repeat(3,300px);">' + "".join(f'<div class="word">{w}</div>' for w in words) + "</div>"
frame("F20", f'''{sp(150)}<div class="eb">One word for the whole year</div>{sp(30)}
  <div class="h">Pick your word<br>for 2027.</div><div class="rule"></div>{wg}{sp(60)}
  <div class="p b">Or bring your own. Comment it below.</div>''')

# ---------- F21: tomorrow, page one (single, 4:5) ----------
frame("F21", f'''{sp(170)}<div class="eb">December 31</div>{sp(30)}
  <div class="h" style="font-size:120px">Tomorrow,<br>page one.</div>{sp(80)}{three(270)}{sp(80)}
  <div class="p">Here's to a year you planned on purpose.</div>''')

# =================== Vertical 9:16 frames (stories + reel cards) ===================
V = dict(w=1080, h=1920)
def vstory(fid, body, **kw):
    frame(fid, body, **{**V, **kw})

# Stories
vstory("S10", f'''{sp(470)}<div class="eb">Quick question</div>{sp(40)}<div class="h" style="font-size:104px">When do you<br>plan your week?</div>{sp(90)}
  <div class="p" style="font-size:46px;line-height:2">☾ Sunday night<br>☀ Monday morning<br>✎ I wing it</div>{sp(80)}<div class="p b">Reply with yours.</div>''')
vstory("S12", f'''{sp(440)}<div class="eb">Sunday reset</div>{sp(40)}<div class="h">Before 2026 closes:</div><div class="rule"></div>
  <div class="p" style="font-size:46px;line-height:1.7">What am I proud of?<br>What am I leaving behind?<br>What do I want more of?</div>''', bg=GREEN, dark=True)
vstory("S13", f'''{sp(380)}<div class="eb">On your gift list?</div>{sp(36)}<div class="h">For the agent<br>planning a big 2027.</div>{sp(90)}{three(290)}{sp(90)}
  <div class="p">Tap the link to shop.</div>''')
vstory("S16", f'''{sp(600)}<div class="eb">Merry Christmas</div>{sp(40)}<div class="h" style="font-size:110px">Rest is part<br>of the plan.</div><div class="rule"></div>
  <div class="p">See you on the other side.</div>''', bg=NAVY, dark=True)
vstory("S17", f'''{sp(360)}<div class="num" style="font-size:300px">6</div><div class="h">days to page one.</div>{sp(90)}{three(290)}{sp(90)}
  <div class="p">The Intentional Agent 2027.<br>Tap the link to shop.</div>''')
vstory("S19", f'''{sp(430)}<div class="eb">One word for 2027</div>{sp(40)}<div class="h" style="font-size:110px">What's<br>your word?</div>{sp(80)}
  <div class="p" style="font-size:52px;line-height:1.8;font-family:Italiana;color:{NAVY}">Focus · Steady · Bold<br>Grow · Brave · Build</div>{sp(80)}<div class="p b">Reply with yours.</div>''')
vstory("S20", f'''{sp(420)}<div class="eb">December 31</div>{sp(40)}<div class="h" style="font-size:124px">Tomorrow,<br>page one.</div>{sp(100)}{three(290)}{sp(100)}
  <div class="p">Tap the link to shop.</div>''')

# Reel cards: R4 countdown (02 Momentum)
vstory("R4_1", f'''{sp(640)}<div class="eb">Planning season</div>{sp(40)}<div class="h" style="font-size:150px">16 days<br>to page one.</div>''', bg=NAVY, dark=True, sig=False)
vstory("R4_2", f'''{sp(560)}{three(300)}{sp(80)}<div class="h">Navy, plum or green.</div>''', sig=False)
vstory("R4_3", f'''{sp(470)}<div class="h">Every month,<br>a plan.</div>{sp(70)}<img class="page" src="{A}/month.png" style="width:1000px">''', sig=False)
vstory("R4_4", f'''{sp(470)}<div class="h">Every week,<br>your people.</div>{sp(70)}<img class="page" src="{A}/people.png" style="width:1000px">''', sig=False)
vstory("R4_5", f'''{sp(470)}<div class="h">Every Sunday,<br>a CEO Meeting.</div>{sp(70)}<img class="page" src="{A}/ceo.png" style="width:1000px">''', sig=False)
vstory("R4_6", f'''{sp(560)}<div class="h" style="font-size:120px">The Intentional<br>Agent 2027</div>{sp(70)}<div class="p">Link in bio.</div>''', bg=NAVY, dark=True)

# R5: Weekly CEO Meeting in 5 steps (03 Clear Path)
vstory("R5_0", f'''{sp(600)}<div class="eb">How it works</div>{sp(40)}<div class="h" style="font-size:120px">The Weekly<br>CEO Meeting</div>{sp(50)}<div class="p">5 steps. 30 minutes. Sunday.</div>''', sig=False)
steps = ["Look back: wins, what worked,<br>what didn't.", "Score your daily habits<br>against your goal.", "Check every active deal<br>and its next step.",
         "List who you'll follow up<br>with, and why.", "Pick your top three<br>for next week."]
for i, s in enumerate(steps, 1):
    vstory(f"R5_{i}", f'''{sp(520)}<div class="num" style="font:500 220px Mont">{i}</div>{sp(30)}<div class="h" style="font-size:80px">{s}</div>''', sig=False)
vstory("R5_6", f'''{sp(420)}<div class="h">Every week of 2027,<br>ready to fill in.</div>{sp(70)}<img class="page" src="{A}/ceo.png" style="width:1000px">{sp(70)}<div class="p">Link in bio.</div>''')

# R6: workbook tonight (04 Daily Number)
vstory("R6_1", f'''{sp(640)}<div class="eb">No shipping</div>{sp(40)}<div class="h" style="font-size:140px">Find your daily<br>number tonight.</div>''', bg=NAVY, dark=True, sig=False)
for i, (a, b) in enumerate([("Your Net Goal", "$180,000"), ("Closings", "20"), ("Appointments", "40"), ("Conversations a day", "≈ 2")], 2):
    vstory(f"R6_{i}", f'''{sp(640)}<div class="eb">{a}</div>{sp(30)}<div class="num" style="font-size:200px">{b}</div>{sp(20)}<div class="p" style="font-size:30px;color:#8a8170">Example numbers. Yours will differ.</div>''', sig=False)
vstory("R6_6", f'''{sp(380)}<div class="eb">The Business Planning Workbook</div>{sp(30)}<div class="h">Print it tonight.</div>{sp(60)}
  <img src="{A}/wb_covers.png" style="width:920px">{sp(50)}<div class="p b" style="color:{GOLDL}">$15 printable download</div>{sp(20)}<div class="p">itsintentionallyyours.com</div>''', bg=NAVY, dark=True)

# R7: what a 10 looks like (05 Golden Hour)
vstory("R7_0", f'''{sp(680)}<div class="h" style="font-size:120px">What does a 10<br>look like?</div>{sp(50)}<div class="p">A slow exercise for the last week of the year.</div>''', bg=GREEN, dark=True, sig=False)
for i, a in enumerate(areas, 1):
    vstory(f"R7_{i}", f'''{sp(760)}<div class="h" style="font-size:150px">{a}</div>{sp(40)}<div class="p" style="color:{GOLD}">___ / 10</div>''', sig=False)
vstory("R7_7", f'''{sp(620)}<div class="h">Rate each one.<br>Then write what<br>a 10 looks like.</div>{sp(60)}<div class="p">Save this for a quiet hour.</div>''', bg=GREEN, dark=True)

# R8: pick your word (06 Breakthrough)
vstory("R8_0", f'''{sp(700)}<div class="eb">One word for 2027</div>{sp(40)}<div class="h" style="font-size:140px">Pick yours.</div>''', bg=PLUM, dark=True, sig=False)
for i, w in enumerate(words, 1):
    vstory(f"R8_{i}", f'''{sp(800)}<div class="h" style="font-size:200px">{w}</div>''', sig=False)
vstory("R8_10", f'''{sp(700)}<div class="h" style="font-size:120px">What's yours?</div>{sp(50)}<div class="p">Comment it below.</div>''', bg=PLUM, dark=True)

# R9: plan your first week (07 Forward)
vstory("R9_1", f'''{sp(660)}<div class="eb">Sunday, January 3</div>{sp(40)}<div class="h" style="font-size:130px">Plan your first<br>week of 2027.</div>''', bg=NAVY, dark=True, sig=False)
vstory("R9_2", f'''{sp(470)}<div class="h">Three goals<br>for the week.</div>{sp(70)}<img class="page" src="{A}/people.png" style="width:1000px">''', sig=False)
vstory("R9_3", f'''{sp(470)}<div class="h">Up to 20 people<br>to reach out to.</div>{sp(70)}<img class="page" src="{A}/people.png" style="width:1000px">''', sig=False)
vstory("R9_4", f'''{sp(470)}<div class="h">And the month<br>at a glance.</div>{sp(70)}<img class="page" src="{A}/month.png" style="width:1000px">''', sig=False)
vstory("R9_5", f'''{sp(540)}<div class="h">Your first week<br>starts on page one.</div>{sp(70)}{three(290)}{sp(70)}<div class="p">Link in bio.</div>''')

json.dump(FRAMES, open(f"{B}/out/frames.json", "w"), indent=1)
print(len(FRAMES), "frames")
