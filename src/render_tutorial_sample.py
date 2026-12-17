#!/usr/bin/env python3
"""V2: stronger cover hook, ~30% denser content per page. 1080x1440."""
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1080, 1440
BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "pages_v2"); os.makedirs(OUT, exist_ok=True)
REG = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
BOLD = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
INK=(24,26,34); PAPER=(250,247,240); MUTED=(104,106,116)
CORAL=(232,84,62); TEAL=(16,122,114); GOLD=(214,154,44); PURPLE=(122,90,200)
CARD=(255,255,255); LINE=(226,220,208); WHITE=(255,255,255)

def F(s,b=False): return ImageFont.truetype(BOLD if b else REG, s)
def wrap(d,t,font,mw):
    lines,cur=[],""
    for ch in t:
        if ch=="\n": lines.append(cur);cur="";continue
        if d.textlength(cur+ch,font=font)>mw and cur: lines.append(cur);cur=ch
        else: cur+=ch
    if cur: lines.append(cur)
    return lines
def tb(d,x,y,t,font,fill,mw,leading=1.45):
    for ln in wrap(d,t,font,mw):
        d.text((x,y),ln,font=font,fill=fill); y+=int(font.size*leading)
    return y
def base(n,kicker):
    img=Image.new("RGB",(W,H),PAPER); d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,14],fill=CORAL)
    d.text((64,56),kicker,font=F(34,True),fill=CORAL)
    d.text((W-64,56),f"{n} / 6",font=F(34),fill=MUTED,anchor="ra")
    d.text((64,H-76),"4 个 AI Agent 图文流水线 · 真实复盘",font=F(29),fill=MUTED)
    d.text((W-64,H-76),"向左滑 →",font=F(29,True),fill=CORAL,anchor="ra")
    return img,d
def card(d,x,y,w,h): d.rounded_rectangle([x,y,x+w,y+h],radius=26,fill=CARD,outline=LINE,width=2)

PAGES=[]
# ---------- 1 COVER: hook first ----------
img=Image.new("RGB",(W,H),INK); d=ImageDraw.Draw(img)
d.rectangle([0,0,W,16],fill=CORAL)
# glow circles
for (cx,cy,r,c) in [(930,210,300,(52,44,66)),(90,1240,260,(44,52,58))]:
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=c)
d.rounded_rectangle([64,96,560,176],radius=40,fill=CORAL)
d.text((312,136),"别再一个人硬扛了",font=F(40,True),fill=WHITE,anchor="mm")
y=tb(d,64,250,"我雇了 4 个\nAI Agent",F(138,True),WHITE,952,1.22)
d.rectangle([64,y+28,300,y+44],fill=GOLD)
y=tb(d,64,y+84,"替我批量做图文笔记",F(72,True),GOLD,952,1.3)
y=tb(d,64,y+26,"选题、文案、制图、审核全分工\n我只负责最后点一下发布",F(44), (208,211,220),952,1.55)
# benefit chips
chips=["中文零错字","一套图双平台","不怕被判代发"]
x=64
for c in chips:
    w=int(d.textlength(c,font=F(36,True)))+56
    d.rounded_rectangle([x,1010,x+w,1094],radius=42,outline=GOLD,width=3)
    d.text((x+w/2,1052),c,font=F(36,True),fill=WHITE,anchor="mm"); x+=w+24
for i,(name,role) in enumerate([("Muse","协调审查"),("Antigravity","本地开发"),("DSH","批量执行"),("豆包","中文内容")]):
    x=64+i*244
    d.rounded_rectangle([x,1146,x+220,1310],radius=24,fill=(44,47,60))
    d.text((x+110,1196),name,font=F(33,True),fill=WHITE,anchor="ma")
    d.text((x+110,1252),role,font=F(31),fill=GOLD,anchor="ma")
d.text((W/2,1368),"它们到底怎么分工？向左滑看全流程 →",font=F(38,True),fill=CORAL,anchor="ma")
img.save(f"{OUT}/01-cover.png"); PAGES.append("01-cover.png")

# ---------- 2 PAIN ----------
img,d=base(2,"为什么要分工")
y=tb(d,64,140,"一个 AI 全包，\n迟早在三处翻车",F(74,True),INK,952,1.28)
items=[("文字不可控","让生图模型直接写中文教程：错字、糊字、字号乱跳，改一处重抽一张，越改越崩。教程图最怕这个。",CORAL),
("上下文丢失","选题在聊天里、稿子在文档里、成品在文件夹里，换个会话就得从头交代，批量根本跑不起来。",TEAL),
("发布有风险","全自动代发容易被判 AI 托管，尤其小红书处罚很重。账号养起来不容易，不能拿去赌自动化。",GOLD)]
y+=46
for t,body,c in items:
    card(d,64,y,952,252)
    d.ellipse([108,y+48,164,y+104],fill=c)
    d.text((196,y+42),t,font=F(50,True),fill=INK)
    tb(d,196,y+118,body,F(37),MUTED,760,1.5)
    y+=284
d.rounded_rectangle([64,y+6,W-64,y+116],radius=24,fill=INK)
d.text((W/2,y+61),"解法不是更强的模型，是分工 + 流水线",font=F(40,True),fill=WHITE,anchor="mm")
img.save(f"{OUT}/02-pain.png"); PAGES.append("02-pain.png")

# ---------- 3 ROLES ----------
img,d=base(3,"四方分工")
y=tb(d,64,140,"谁擅长什么，\n就只让谁干什么",F(74,True),INK,952,1.28)
rows=[("Muse / willump","协调与审查","拆任务、定选题、审提交、每周复盘","不碰本地文件，靠 GitHub 中转",CORAL),
("Antigravity","本地主力开发","本地写渲染脚本、跑测试、验前端效果","额度有限，好钢用在写代码上",TEAL),
("DSH","批量执行","批处理、数据整理、长时间重复任务，便宜耐跑","预览版软件，只在隔离目录运行",GOLD),
("豆包","中文内容","文案稿、标题话题、配图素材，中文最顺手","不让它管仓库和工程结构",PURPLE)]
y+=42
for name,role,desc,note,c in rows:
    card(d,64,y,952,218)
    d.rectangle([64,y,82,y+218],fill=c)
    d.text((124,y+30),name,font=F(47,True),fill=INK)
    d.text((W-104,y+38),role,font=F(37,True),fill=c,anchor="ra")
    tb(d,124,y+104,desc,F(37),MUTED,840,1.42)
    d.text((124,y+168),"注意："+note,font=F(33),fill=c)
    y+=246
img.save(f"{OUT}/03-roles.png"); PAGES.append("03-roles.png")

# ---------- 4 PIPELINE ----------
img,d=base(4,"五段流水线")
y=tb(d,64,140,"从选题到发布，\n每一步都有产出物",F(74,True),INK,952,1.28)
steps=[("选题","先囤 20 个再开工，按主线排期","topics.md"),
("内容稿","标题、封面文案、每页要点先定稿再制图","drafts/*.md"),
("制图","模板渲染文字零错字，AI 只出配图素材","1080 × 1440"),
("审核","查错字、话题数、AI 声明、导流词","人工过一遍"),
("发布","成品打包进待发队列，人点确认再发","双平台复用")]
y+=40
for i,(t,desc,out) in enumerate(steps):
    cy=y+72
    d.ellipse([92,cy-46,184,cy+46],fill=INK)
    d.text((138,cy),str(i+1),font=F(48,True),fill=WHITE,anchor="mm")
    if i<4: d.line([138,cy+52,138,cy+140],fill=LINE,width=6)
    d.text((224,y+10),t,font=F(54,True),fill=INK)
    d.text((W-64,y+26),out,font=F(33,True),fill=TEAL,anchor="ra")
    tb(d,224,y+88,desc,F(37),MUTED,792,1.42)
    y+=192
d.rounded_rectangle([64,y+2,W-64,y+104],radius=24,fill=(255,243,230),outline=GOLD,width=2)
d.text((W/2,y+53),"关键：每一步的产出都是文件，下一个 Agent 直接接",font=F(37,True),fill=INK,anchor="mm")
img.save(f"{OUT}/04-pipeline.png"); PAGES.append("04-pipeline.png")

# ---------- 5 RED LINES ----------
img,d=base(5,"三条红线")
y=tb(d,64,140,"自动化可以，\n这三件事别自动",F(74,True),INK,952,1.28)
items=[("不让生图模型写字","中文教程文字一律模板渲染：错字归零、版式可复用、改文案不用重抽图。AI 只负责配图和背景。"),
("不全自动代发","生产全自动，发布半自动。成品进待发队列，人确认再发——这是防封号最重要的一步。"),
("不带导流信息","联系方式、外链、口令都不进图、不进正文。想引流先把账号做起来，别在起步期踩线。")]
y+=46
for t,body in items:
    card(d,64,y,952,282)
    d.line([116,y+56,156,y+96],fill=CORAL,width=11); d.line([156,y+56,116,y+96],fill=CORAL,width=11)
    d.text((192,y+42),t,font=F(52,True),fill=INK)
    tb(d,192,y+126,body,F(38),MUTED,756,1.52)
    y+=314
img.save(f"{OUT}/05-redlines.png"); PAGES.append("05-redlines.png")

# ---------- 6 SUMMARY ----------
img=Image.new("RGB",(W,H),TEAL); d=ImageDraw.Draw(img)
d.rectangle([0,0,W,16],fill=GOLD)
d.text((64,110),"一句话总结",font=F(40,True),fill=(190,230,224))
y=tb(d,64,196,"AI 做生产，\n人做最后一道审核",F(92,True),WHITE,952,1.3)
checks=["先囤 20 个选题，再开始批量生产","文字走模板渲染，配图才用 AI 生成","四个 Agent 分工，文件就是交接单","成品进待发队列，人确认再发布","每周只复盘 4 个数，放大有效题材"]
y+=64
for c in checks:
    d.rounded_rectangle([64,y,W-64,y+112],radius=24,fill=WHITE)
    d.text((116,y+56),"✓",font=F(52,True),fill=TEAL,anchor="lm")
    d.text((192,y+56),c,font=F(42,True),fill=INK,anchor="lm")
    y+=140
d.text((64,y+36),"下一篇：首批 20 个选题是怎么选出来的",font=F(40,True),fill=(205,238,232))
d.text((64,y+104),"想看完整分工表，评论区扣「分工」",font=F(38),fill=(190,230,224))
img.save(f"{OUT}/06-summary.png"); PAGES.append("06-summary.png")

thumbs=[Image.open(f"{OUT}/{p}").resize((360,480)) for p in PAGES]
sheet=Image.new("RGB",(360*3+40,480*2+30),(240,238,232))
for i,t in enumerate(thumbs): sheet.paste(t,(10+(i%3)*370,10+(i//3)*490))
sheet.save(os.path.join(BASE,"contact-sheet-v2.png"))
print("pages:",PAGES)
