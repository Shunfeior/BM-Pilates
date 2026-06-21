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

def spec_row(label, value):
    return mk_frame("row", width="fill_container", layout="horizontal", gap=8, padding=4, children=[
        mk_text(label, fill="$--accent", fontSize=11, fontWeight="600", width=120),
        mk_text(value, fill="$--foreground", fontSize=11, width="fill_container"),
    ])

# ====== BOARD 1: 404 页面 ======
page_404 = mk_frame("404页面", width=720, layout="vertical", gap=16, padding=20, fill="$--background", children=[
    mk_text("404 页面设计规范", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("未找到页面的品牌化提示，避免冷冰冰的默认404", fill="$--muted-foreground", fontSize=12),
    
    mk_frame("preview", width="fill_container", layout="vertical", gap=12, padding=24, fill="$--card", cornerRadius=12, children=[
        mk_text("这个页面去上普拉提了，暂时不在", fill="$--foreground", fontSize=24, fontWeight="700"),
        mk_text("您访问的页面可能已被移除、链接错误或正在维护中。", fill="$--muted-foreground", fontSize=13),
        mk_frame("illustration-placeholder", width=400, height=200, fill="#e8e5df", cornerRadius=8, children=[
            mk_text("插画占位区", fill="$--muted-foreground", fontSize=14, fontWeight="600"),
            mk_text("建议：普拉提器械或人体线条简约插画", fill="$--muted-foreground", fontSize=11),
        ]),
        mk_frame("actions", width="fill_container", layout="horizontal", gap=12, padding=0, children=[
            mk_frame("btn-primary", width=160, height=44, fill="$--primary", cornerRadius=8, children=[
                mk_text("返回首页", fill="$--primary-foreground", fontSize=14, fontWeight="600"),
            ]),
            mk_frame("btn-secondary", width=160, height=44, fill="$--secondary", cornerRadius=8, children=[
                mk_text("浏览课程", fill="$--secondary-foreground", fontSize=14, fontWeight="600"),
            ]),
        ]),
    ]),
    
    mk_frame("specs", width="fill_container", layout="vertical", gap=4, padding=12, fill="$--card", cornerRadius=8, children=[
        mk_text("实现要点", fill="$--foreground", fontSize=13, fontWeight="600"),
        spec_row("布局", "居中垂直排列，padding-top: 120px"),
        spec_row("插画", "普拉提主题简约线条插画，品牌暖色调"),
        spec_row("标题", "Noto Serif SC 700, 字号 28-32"),
        spec_row("说明文", "Inter 400, 字号 14, $--muted-foreground"),
        spec_row("主CTA", "$--primary 按钮，「返回首页」"),
        spec_row("次CTA", "$--secondary 按钮，「浏览课程」"),
        spec_row("HTTP状态", "返回 404 状态码以正确告知搜索引擎"),
        spec_row("Navbar", "包含完整导航栏，帮助用户重新定位"),
    ]),
])
page_404["x"] = 26300
page_404["y"] = -2077

# ====== BOARD 2: Toast 通知系统 ======
def toast_card(name, bg, icon, desc, anim):
    return mk_frame(name, width="fill_container", layout="vertical", gap=6, padding=12, fill=bg, cornerRadius=8, children=[
        mk_text(icon, fill="$--foreground", fontSize=20, fontWeight="700", width=24),
        mk_text(desc, fill="$--foreground", fontSize=11, lineHeight="1.4"),
        mk_text(anim, fill="$--muted-foreground", fontSize=10),
    ])

toast_system = mk_frame("全局Toast通知", width=720, layout="vertical", gap=16, padding=20, fill="$--background", children=[
    mk_text("全局 Toast 通知系统", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("操作反馈的即时通知 — 品牌化、温和、不打断", fill="$--muted-foreground", fontSize=12),
    
    mk_frame("toasts", width="fill_container", layout="horizontal", gap=12, padding=0, children=[
        toast_card("success", "#e8f5e0", "OK", "预约成功：已收到你的预约，教练会尽快联系你", "顶部滑入 → 3s后自动消失 → 淡出"),
        toast_card("error", "#fce4e4", "!", "提交失败：请检查网络后重试", "顶部滑入 + 微抖动 → 手动关闭"),
        toast_card("info", "#e8f0fa", "i", "链接已复制到剪贴板", "顶部滑入 → 2s后自动消失"),
    ]),
    
    mk_frame("specs", width="fill_container", layout="vertical", gap=4, padding=12, fill="$--card", cornerRadius=8, children=[
        mk_text("实现要点", fill="$--foreground", fontSize=13, fontWeight="600"),
        spec_row("位置", "页面顶部居中，距顶16px"),
        spec_row("宽度", "max-width: 480px, min-width: 320px"),
        spec_row("圆角", "cornerRadius: 12px"),
        spec_row("阴影", "0 4px 16px rgba(0,0,0,0.08)"),
        spec_row("入场动画", "translateY(-100%) → translateY(0), 300ms ease-out"),
        spec_row("出场动画", "opacity 1→0, 200ms ease-in"),
        spec_row("成功底色", "#e8f5e0, icon: check-circle"),
        spec_row("错误底色", "#fce4e4, icon: alert-circle"),
        spec_row("信息底色", "#e8f0fa, icon: info"),
        spec_row("z-index", "9999, 浮于所有内容之上"),
        spec_row("无障碍", "role='alert', aria-live='polite'"),
    ]),
])
toast_system["x"] = 26300
toast_system["y"] = -1057

# ====== BOARD 3: Easter Egg ======
easter_egg = mk_frame("EasterEgg彩蛋", width=720, layout="vertical", gap=16, padding=20, fill="$--background", children=[
    mk_text("品牌彩蛋 & 隐藏交互", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("让探索者会心一笑的小惊喜 — 不打扰任务，只奖励好奇心", fill="$--muted-foreground", fontSize=12),
    
    mk_frame("eggs", width="fill_container", layout="vertical", gap=10, padding=0, children=[
        mk_frame("egg1", width="fill_container", layout="vertical", gap=6, padding=16, fill="$--card", cornerRadius=8, children=[
            mk_text("Logo 呼吸动画", fill="$--foreground", fontSize=14, fontWeight="600"),
            spec_row("触发", "鼠标悬停 Logo 超过 1.5s"),
            spec_row("效果", "Logo 微呼吸（scale 1.03 → 1.0, 2s ease-in-out 循环）"),
            spec_row("subtle", "极轻微，不干扰导航，只为品牌注入生命感"),
        ]),
        mk_frame("egg2", width="fill_container", layout="vertical", gap=6, padding=16, fill="$--card", cornerRadius=8, children=[
            mk_text("连续点击彩蛋", fill="$--foreground", fontSize=14, fontWeight="600"),
            spec_row("触发", "连续点击 Logo 5 次（2s 内）"),
            spec_row("效果", "页面背景 3s 内渐变从 #F5F3EE → #e8f5e0 → #F5F3EE"),
            spec_row("文案", "页面底部浮现一行小字：「你发现了我们的秘密」"),
        ]),
        mk_frame("egg3", width="fill_container", layout="vertical", gap=6, padding=16, fill="$--card", cornerRadius=8, children=[
            mk_text("页面底部隐藏问候", fill="$--foreground", fontSize=14, fontWeight="600"),
            spec_row("触发", "滚动到任意页面最底部后再向下滚 100px"),
            spec_row("效果", "页脚下方淡入一行字：「BM Pilates — 科学唤醒身体」"),
            spec_row("subtle", "致敬 Apple 的「Designed by Apple in California」"),
        ]),
    ]),
    
    mk_frame("rules", width="fill_container", layout="vertical", gap=4, padding=12, fill="$--card", cornerRadius=8, children=[
        mk_text("彩蛋设计原则", fill="$--foreground", fontSize=13, fontWeight="600"),
        mk_text("1. 不干扰核心任务流 — 所有彩蛋都是可选的、被动的", fill="$--foreground", fontSize=11),
        mk_text("2. 发现成本低 — 自然行为触发（悬停、滚动、连续点击），不需要记忆指令", fill="$--foreground", fontSize=11),
        mk_text("3. 符合品牌气质 — 优雅克制，不做搞怪特效", fill="$--foreground", fontSize=11),
        mk_text("4. 性能零影响 — 所有彩蛋均在用户交互后懒加载，不增加首屏负担", fill="$--foreground", fontSize=11),
    ]),
])
easter_egg["x"] = 26300
easter_egg["y"] = 163

new_boards = [page_404, toast_system, easter_egg]
for b in new_boards:
    data['children'].append(b)

with open('design/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, ensure_ascii=False)

print(f"Phase 3 boards: {len(new_boards)} added, total nodes: {len(data['children'])}")
for b in new_boards:
    print(f"  {b['name']} @({b['x']}, {b['y']})")
