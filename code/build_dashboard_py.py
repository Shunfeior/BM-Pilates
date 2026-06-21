#!/usr/bin/env python3
"""Build Dashboard page using lunaris $-- design tokens from P9v3c2."""
import json
import uuid
import os

PEN_FILE = "/Users/imac/Workspace/BM-Pilates/design/lunaris design system components-Forest Sage-亮绿.pen"

def uid():
    return uuid.uuid4().hex[:8]

def load_pen(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f)

def save_pen(path, data):
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ── Sizing helpers ──
FC = "fill_container"
def fc(fb=None):
    return FC if fb is None else f"fill_container({fb})"

# ── Token shortcuts ──
T = {
    "bg": "$--background",        # #F5F3EE
    "card": "$--card",            # #FFFFFF
    "fg": "$--foreground",        # #1B3A28
    "muted": "$--muted-foreground",  # #4A6B52
    "accent": "$--accent",        # #4A8C5E
    "primary": "$--primary",      # #9bce76
    "primary_fg": "$--primary-foreground",  # #FFFFFF
    "secondary": "$--secondary",  # #C8DBBC
    "border": "$--border",        # #D4DCD0
    "ring": "$--ring",            # #2D5E3A
    "sbar": "$--sidebar",         # #F5F3EE
    "sbar_fg": "$--sidebar-foreground",     # #4A6B52
    "sbar_accent": "$--sidebar-accent",     # #C8DBBC
    "sbar_accent_fg": "$--sidebar-accent-foreground",  # #1B3A28
    "sbar_border": "$--sidebar-border",     # #D4DCD0
    "success": "$--color-success",          # #DFE6E1
    "success_fg": "$--color-success-foreground",  # #004D1A
    "font_body": "$--font-secondary",       # Inter
    "font_heading": "$--font-chinese-heading", # Noto Serif SC
    "font_primary": "$--font-primary",      # Funnel Sans
    "radius_m": "$--radius-m",   # 16
    "radius_pill": "$--radius-pill",  # 999
    "radius_none": "$--radius-none",  # 0
}

# ── Node builders ──
def text(name, content, size=13, weight="400", fill=T["fg"],
         font=T["font_body"], twidth=FC, lineH=None):
    n = {
        "type": "text", "name": name,
        "content": content,
        "fontFamily": font,
        "fontSize": size,
        "fontWeight": weight,
        "fill": fill,
        "textGrowth": "fixed-width",
        "width": twidth,
    }
    if lineH:
        n["lineHeight"] = lineH
    return n

def hstack(name, children, **kw):
    n = {"type": "frame", "name": name, "layout": "horizontal", "children": children}
    n.update(kw)
    return n

def vstack(name, children, **kw):
    n = {"type": "frame", "name": name, "layout": "vertical", "children": children}
    n.update(kw)
    return n

def card_section(title_text, body_children):
    """Card with header + body (no footer)."""
    return {
        "type": "frame", "name": title_text,
        "layout": "vertical",
        "width": FC,
        "fill": T["card"],
        "stroke": T["border"],
        "strokeWidth": 1,
        "strokeAlignment": "inner",
        "children": [
            vstack("Header", [
                text("Title", title_text, size=16, weight="600", font=T["font_heading"])
            ], padding=[16, 24, 8, 24], width=FC),
            vstack("Body", body_children,
                   padding=[8, 24, 16, 24], gap=4, width=FC),
        ]
    }

def primary_btn(name, label):
    return {
        "type": "frame", "name": name,
        "layout": "horizontal",
        "height": 36,
        "alignItems": "center",
        "justifyContent": "center",
        "padding": [0, 20, 0, 20],
        "cornerRadius": T["radius_pill"],
        "fill": T["primary"],
        "children": [
            text("Label", label, size=13, weight="500", fill=T["primary_fg"])
        ]
    }

def outline_btn(name, label):
    return {
        "type": "frame", "name": name,
        "layout": "horizontal",
        "height": 36,
        "alignItems": "center",
        "justifyContent": "center",
        "padding": [0, 16, 0, 16],
        "cornerRadius": T["radius_pill"],
        "fill": T["card"],
        "stroke": T["border"],
        "strokeWidth": 1,
        "strokeAlignment": "inner",
        "children": [
            text("Label", label, size=13, weight="500", fill=T["fg"])
        ]
    }

# ── Page sections ──

def build_sidebar():
    """Sidebar using $--sidebar tokens."""
    def nav_item(label, active=False):
        return {
            "type": "frame",
            "name": f"Nav: {label}",
            "layout": "horizontal",
            "width": FC,
            "height": 36,
            "alignItems": "center",
            "padding": [0, 12, 0, 12],
            "gap": 16,
            "cornerRadius": T["radius_pill"],
            "fill": T["sbar_accent"] if active else None,
            "children": [
                {
                    "type": "icon", "name": "Icon",
                    "library": "Material Symbols Sharp",
                    "icon": "dashboard", "weight": 100,
                    "width": 24, "height": 24,
                    "fill": T["sbar_accent_fg"] if active else T["sbar_fg"]
                },
                text("Label", label, size=14,
                     weight="500" if active else "400",
                     fill=T["sbar_accent_fg"] if active else T["sbar_fg"],
                     lineH=1.5),
            ]
        }

    def sdivider():
        return {"type": "frame", "name": "Divider", "width": FC, "height": 1, "fill": T["sbar_border"]}

    def section_title(title):
        return vstack(f"Section: {title}", [
            text("Title", title, size=12, weight="500", font=T["font_primary"], fill=T["sbar_fg"], lineH=1.14)
        ], padding=[8, 16, 8, 16], width=FC)

    nav = [
        nav_item("总览", active=True), sdivider(),
        section_title("内容管理"),
        nav_item("课程管理"), nav_item("Q&A 管理"), nav_item("知识库管理"),
        nav_item("导师管理"), nav_item("客户见证"), sdivider(),
        section_title("页面配置"),
        nav_item("首页配置"), nav_item("导航配置"), sdivider(),
        nav_item("媒体库"), sdivider(),
        section_title("审核中心"),
        nav_item("Q&A 审核"), nav_item("翻译审核"), sdivider(),
        nav_item("发布中心"), sdivider(),
        section_title("系统设置"),
        nav_item("站点设置"), nav_item("SEO & GEO"), sdivider(),
        nav_item("版本历史"),
    ]

    return {
        "type": "frame", "name": "Sidebar",
        "layout": "vertical",
        "width": 240,
        "height": FC,
        "fill": T["sbar"],
        "stroke": T["sbar_border"],
        "strokeWidth": {"right": 1},
        "strokeAlignment": "outer",
        "gap": 0,
        "children": [
            # Logo
            vstack("Sidebar Header", [
                text("Logo", "BM Admin", size=14, weight="700", fill=T["fg"],
                     font=T["font_body"]),
            ], padding=[0, 0, 0, 20], justifyContent="center", width=FC, height=56),
            # Divider
            {"type": "frame", "name": "Header Divider", "width": FC, "height": 1, "fill": T["sbar_border"]},
            # Nav
            vstack("Sidebar Content", nav, padding=[12, 12, 12, 12], gap=0, width=FC, height=FC),
            # Footer divider
            {"type": "frame", "name": "Footer Divider", "width": FC, "height": 1, "fill": T["sbar_border"]},
            # User
            hstack("Sidebar Footer", [
                {"type": "ellipse", "name": "Avatar", "width": 28, "height": 28, "fill": T["accent"]},
                vstack("User Info", [
                    text("Name", "管理员", size=12, weight="500", fill=T["fg"], font=T["font_body"]),
                    text("Role", "超级管理员", size=11, weight="400", fill=T["muted"], font=T["font_body"]),
                ], width=FC, gap=0),
            ], alignItems="center", padding=[0, 14, 0, 14], gap=10, width=FC, height=56),
        ]
    }


def build_topbar():
    return hstack("Top Bar", [
        text("Breadcrumb", "总览 / Dashboard", size=12, weight="400", fill=T["muted"]),
        hstack("Actions", [
            outline_btn("生成预览", "生成预览"),
            primary_btn("新建", "+ 新建"),
        ], gap=12, alignItems="center"),
    ], alignItems="center", justifyContent="space_between",
       padding=[0, 32, 0, 24], width=FC, height=56,
       fill=T["card"], stroke=T["border"],
       strokeWidth={"bottom": 1}, strokeAlignment="inner")


def build_kpi_cards():
    data = [
        ("课程总数", "12", "2 项待发布"),
        ("问答总数", "64", "6 条待审核"),
        ("文章总数", "9", "全部已发布"),
        ("待审核", "6", "3 条新提问"),
        ("待发布", "3", "2 条翻译缺失"),
    ]
    cards = []
    for label, value, trend in data:
        cards.append(vstack(f"KPI: {label}", [
            text("Label", label, size=11, weight="500", fill=T["muted"]),
            text("Value", value, size=28, weight="700", fill=T["fg"], font=T["font_heading"]),
            text("Trend", trend, size=11, weight="400", fill=T["accent"]),
        ], padding=[20, 24, 20, 24], gap=8, width=FC, height=108,
           fill=T["card"], stroke=T["border"],
           strokeWidth=1, strokeAlignment="inner"))
    return hstack("KPI Row", cards, gap=16, width=FC)


def build_todo_queue():
    items = [
        ("Q&A 待审核 (5)", "去审核"),
        ("翻译待审核 (2)", "去审核"),
        ("待发布内容 (10)", "去发布"),
    ]
    rows = []
    for txt, act in items:
        rows.append(hstack("Row", [
            text("Text", txt, size=13),
            text("Action", act, size=13, weight="500", fill=T["accent"]),
        ], alignItems="center", justifyContent="space_between", width=FC, height=36))
    return card_section("待办队列", rows)


def build_geo_health():
    items = [
        ("FAQ Schema 覆盖", "64/64 ✓", True),
        ("Article Schema", "7/7 ✓", True),
        ("Sitemap", "6小时前更新", True),
    ]
    rows = []
    for txt, status, ok in items:
        rows.append(hstack("Row", [
            text("Text", txt, size=13),
            text("Status", status, size=13, weight="500",
                 fill=T["success_fg"] if ok else T["muted"]),
        ], alignItems="center", justifyContent="space_between", width=FC, height=36))
    return card_section("GEO 健康", rows)


def build_activity_table():
    cols = [("内容", 300), ("类型", 160), ("状态", 160), ("更新时间", 160), ("操作", FC)]
    header_cells = [
        text(f"Col: {n}", n, size=12, weight="600", fill=T["muted"], twidth=w)
        for n, w in cols
    ]
    header = hstack("Table Header", header_cells,
                    alignItems="center", padding=[0, 24, 0, 24],
                    width=FC, height=40, fill=T["secondary"],
                    stroke=T["border"], strokeWidth={"bottom": 1}, strokeAlignment="inner")

    data = [
        ("体态矫正私教课", "课程", "已发布", "2026-06-15 10:30"),
        ("产后多久开始练普拉提？", "Q&A", "已发布", "2026-06-14 14:20"),
        ("普拉提基础入门指南", "知识库", "草稿", "2026-06-13 09:15"),
    ]
    rows = []
    for name, typ, status, time in data:
        pub = (status == "已发布")
        sc, sb = (T["success_fg"], T["success"]) if pub else (T["muted"], T["secondary"])
        rows.append(hstack("Table Row", [
            text("Name", name, size=13, twidth=300),
            text("Type", typ, size=13, fill=T["muted"], twidth=160),
            hstack("Status Cell", [
                vstack("Badge", [
                    text("Badge Text", status, size=11, weight="500", fill=sc),
                ], padding=[2, 10, 2, 10], fill=sb, cornerRadius=4)
            ], width=160, height=40, alignItems="center"),
            text("Time", time, size=13, fill=T["muted"], twidth=160),
            text("Action", "编辑", size=13, weight="500", fill=T["accent"], twidth=FC),
        ], alignItems="center", padding=[0, 24, 0, 24], width=FC, height=40, gap=0,
           stroke=T["border"], strokeWidth={"bottom": 1}, strokeAlignment="inner"))

    return vstack("Activity Table", [header] + rows,
                  width=FC, fill=T["card"],
                  stroke=T["border"], strokeWidth=1, strokeAlignment="inner")


def build_quick_actions():
    actions = [
        ("新建课程", True), ("新建文章", True),
        ("审核问答", False), ("生成预览", False), ("发布更新", False),
    ]
    btns = []
    for label, primary in actions:
        btns.append(primary_btn(label, f"+ {label}") if primary else outline_btn(label, label))
    return card_section("快捷入口", btns)


def build_dashboard():
    return {
        "type": "frame",
        "name": "Admin Dashboard",
        "layout": "horizontal",
        "width": 1440,
        "height": 900,
        "clip": True,
        "fill": T["bg"],
        "theme": {"Mode": "Light"},
        "children": [
            build_sidebar(),
            vstack("Main Area", [
                build_topbar(),
                vstack("Content Body", [
                    build_kpi_cards(),
                    hstack("Bottom Row", [
                        build_todo_queue(),
                        build_geo_health(),
                    ], gap=16, width=FC),
                    hstack("Bottom Row 2", [
                        build_activity_table(),
                        build_quick_actions(),
                    ], gap=16, width=FC),
                ], padding=[32, 32, 32, 32], gap=24, width=FC, height=FC),
            ], gap=0, width=FC, height=FC, fill=T["bg"]),
        ]
    }


def main():
    pen = load_pen(PEN_FILE)

    # Remove old admin panel frames
    pen["children"] = [
        c for c in pen["children"]
        if c.get("name") not in ("Admin Panel — Dashboard", "Admin Panel - Test", "Admin Dashboard")
    ]

    # Find empty space
    max_right = 0
    for c in pen["children"]:
        x = c.get("x", 0) or 0
        w = c.get("width", 0) or 0
        if isinstance(w, str): w = 0
        max_right = max(max_right, x + w)

    x = max_right + 80
    y = 0

    # Build and place
    dashboard = build_dashboard()
    dashboard["x"] = x
    dashboard["y"] = y

    pen["children"].append(dashboard)
    save_pen(PEN_FILE, pen)
    print(f"Dashboard saved at x={x}, y={y}")
    print(f"Root children: {len(pen['children'])}")
    print("Done!")

if __name__ == "__main__":
    main()
