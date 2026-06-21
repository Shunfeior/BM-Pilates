import json, random, string

def gen_id():
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(6))

with open('design/BM-Pilates-Design-v1.3.pen', 'r') as f:
    data = json.load(f)

def mk_text(content, fill="$--foreground", fontSize=12, fontWeight="400", lineHeight="1.4", width="fill_container"):
    style = "Semi Bold" if fontWeight in ("600","700") else "Regular"
    return {"type":"text","id":gen_id(),"name":content[:20],"content":content,"fill":fill,"fontSize":fontSize,"fontWeight":fontWeight,"lineHeight":lineHeight,"width":width,"textGrowth":"fixed-width","fontName":{"family":"Inter","style":style}}

def mk_frame(name, width="fill_container", height=None, layout=None, gap=8, padding=12, fill=None, cornerRadius=0, children=None):
    f = {"type":"frame","id":gen_id(),"name":name,"width":width,"layout":layout,"gap":gap,"padding":padding,"cornerRadius":cornerRadius,"theme":{"Mode":"Light"},"children":children or []}
    if height: f["height"] = height
    if fill: f["fill"] = fill
    return f

def sec_card(num, name, animation, trigger, timing):
    """Section animation spec card"""
    bar = mk_frame("bar", width=4, height="fill_container", fill="#4A8C5E", cornerRadius=2)
    content = mk_frame("content", width="fill_container", layout="vertical", gap=4, padding=0, children=[
        mk_text(name, fill="$--foreground", fontSize=14, fontWeight="600"),
        mk_text(animation, fill="$--foreground", fontSize=11, lineHeight="1.5"),
        mk_text(trigger, fill="$--muted-foreground", fontSize=11),
        mk_text(timing, fill="$--accent", fontSize=11),
    ])
    return mk_frame(f"sec-{num}", width="fill_container", layout="horizontal", gap=12, padding=12, fill="$--card", cornerRadius=8, children=[bar, content])

# 9 sections of the homepage
sections = [
    ("01", "Hero", "无入场动画 — 首屏静态呈现", "阈值: 0（默认可见）", "—"),
    ("02", "品牌宣言", "文字逐行淡入 + translateY(20px→0)", "trigger: 30%进入视口", "stagger: 200ms/行, ease-out 600ms"),
    ("03", "课程展示", "CourseCard 错峰淡入（左→右）", "trigger: 20%进入视口", "stagger: 120ms/卡, ease-out 500ms"),
    ("04", "导师团队", "暂不做（此板块不开发）", "—", "—"),
    ("05", "客户见证", "轮播自动推进 + 交叉淡入淡出", "trigger: 25%进入视口", "间隔: 5s, 过渡: 600ms ease"),
    ("06", "文化影响", "图片从两侧滑入（左←左外, 右→右外）", "trigger: 25%进入视口", "duration: 800ms, ease-out"),
    ("07", "Q&A入口", "「已解答 XX 个问题」数字递增动画", "trigger: 30%进入视口", "duration: 1.5s, ease-out, 从0递增"),
    ("08", "知识库", "BlogCard 错峰淡入 + translateY", "trigger: 20%进入视口", "stagger: 100ms/卡, ease-out 500ms"),
    ("09", "页脚", "无动画 — 直接渲染", "—", "—"),
]

sec_rows = [sec_card(num, name, anim, trig, tim) for num, name, anim, trig, tim in sections]

# Technical specs
tech_spec = mk_frame("技术规范", width="fill_container", layout="vertical", gap=6, padding=16, fill="$--card", cornerRadius=8, children=[
    mk_text("实现参考", fill="$--foreground", fontSize=13, fontWeight="600"),
    mk_text("使用 Intersection Observer API，rootMargin: 0px 0px -50px 0px", fill="$--foreground", fontSize=11),
    mk_text("threshold: 0.2（元素20%可见时触发）", fill="$--foreground", fontSize=11),
    mk_text("once: true（每个板块只触发一次，不回退隐藏）", fill="$--foreground", fontSize=11),
    mk_text("初始态：所有动画元素 opacity:0 + translateY(30px)", fill="$--foreground", fontSize=11),
    mk_text("激活时：添加 .in-view class → opacity:1 + translateY(0)", fill="$--foreground", fontSize=11),
    mk_text("无障碍：@media (prefers-reduced-motion) 跳过所有动画，直接显示", fill="$--accent", fontSize=11, fontWeight="500"),
    mk_text("CSS 类名规范：.scroll-reveal / .stagger-item / .counter-animate", fill="$--muted-foreground", fontSize=11),
])

board = mk_frame("首页滚动叙事标注", width=720, layout="vertical", gap=10, padding=20, fill="$--background", children=[
    mk_text("首页滚动叙事动画规范", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("9个板块入场动画 stagger 标注 — 驱动品牌故事线的视觉节奏", fill="$--muted-foreground", fontSize=12),
    mk_frame("sections", width="fill_container", layout="vertical", gap=8, padding=0, children=sec_rows),
    tech_spec,
])

board["x"] = 9305
board["y"] = -2791

data['children'].append(board)

with open('design/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, ensure_ascii=False)

print(f"首页滚动叙事板已添加 @({board['x']}, {board['y']}), 顶层节点: {len(data['children'])}")
