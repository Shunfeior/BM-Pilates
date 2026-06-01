#!/usr/bin/env python3
"""
重建 课程体系 页面 — v2 标签切换 + 网格布局
策略：深拷贝现有 课程体系 页，替换中部 课程展示 区，保留 Navbar 和 页脚。
"""
import json, copy, random, string

def gen_id(length=6):
    """生成随机字母数字 ID"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

# ── 课程数据 ──────────────────────────────────────────
course_data = {
    "体验课": [
        {"name": "全身动静态评估", "price": "¥49", "orig_price": "¥169", "duration": "20分钟/节", "mode": "定制", "tag": "体验课"},
        {"name": "入门私教课", "price": "¥250", "orig_price": "¥585", "duration": "60分钟/节", "mode": "私教", "tag": "体验课"},
        {"name": "大器械普拉提体验", "price": "¥158", "orig_price": "¥298", "duration": "70分钟/节", "mode": "私教", "tag": "体验课"},
    ],
    "正式课": [
        {"name": "体态塑形", "price": "¥398", "orig_price": "¥2392", "duration": "60分钟/节", "mode": "私教", "tag": "体态普拉提"},
        {"name": "脊柱侧弯/青少年塑形", "price": "¥258", "orig_price": "¥600", "duration": "60分钟/节", "mode": "私教", "tag": "体态普拉提"},
        {"name": "孕期普拉提", "price": "¥268", "orig_price": "¥658", "duration": "60分钟/节", "mode": "私教", "tag": "孕产普拉提"},
        {"name": "产后/复健/运动辅导", "price": "¥258", "orig_price": "¥680", "duration": "60分钟/节", "mode": "私教", "tag": "康复普拉提"},
        {"name": "内脏筋膜手法课", "price": "¥350", "orig_price": "¥800", "duration": "60分钟/节", "mode": "私教", "tag": "康复普拉提"},
        {"name": "睡眠/压力/神经调节", "price": "¥350", "orig_price": "¥1000", "duration": "60分钟/节", "mode": "私教", "tag": "康复普拉提"},
    ],
}

def build_course_card(course):
    """基于 v1.3 CourseCard 模板构建一张卡片"""
    # image area (渐变)
    img_id = gen_id()
    tag_id = gen_id(); tag_label_id = gen_id()
    title_id = gen_id()
    dur_id = gen_id(); mode_id = gen_id()
    price_id = gen_id(); price_orig_id = gen_id()
    tag_row_id = gen_id(); info_row_id = gen_id(); price_row_id = gen_id()
    body_id = gen_id()
    card_id = gen_id()

    card = {
        "type": "frame",
        "id": card_id,
        "name": "Component/CourseCard",
        "clip": True,
        "width": 340,
        "fill": "$--card",
        "effect": {"type": "shadow", "shadowType": "outer", "enabled": False, "color": "#0000001A", "offset": {"x": 0, "y": 8}, "blur": 16},
        "layout": "vertical",
        "children": [
            {
                "type": "frame", "id": img_id, "name": "image",
                "width": "fill_container", "height": 200,
                "fill": {"type": "gradient", "gradientType": "linear", "enabled": True, "rotation": 135, "size": {"height": 1},
                         "colors": [{"color": "#C8DBBC", "position": 0}, {"color": "#4A8C5E", "position": 1}]}
            },
            {
                "type": "frame", "id": body_id, "name": "body",
                "width": "fill_container", "layout": "vertical", "gap": 12, "padding": 20,
                "children": [
                    {
                        "type": "frame", "id": tag_row_id, "name": "tag-row",
                        "width": "fill_container", "gap": 8, "children": [
                            {"type": "frame", "id": tag_id, "name": "Component/Tag",
                             "fill": "$--secondary", "cornerRadius": 20, "padding": [4, 12],
                             "justifyContent": "center", "alignItems": "center", "children": [
                                 {"type": "text", "id": tag_label_id, "name": "label",
                                  "fill": "$--secondary-foreground", "content": course["tag"],
                                  "fontFamily": "\\$font-family-body", "fontSize": "$font-size-xs", "fontWeight": "500"}
                             ]}
                        ]
                    },
                    {"type": "text", "id": title_id, "name": "title",
                     "fill": "$--foreground", "textGrowth": "fixed-width", "width": "fill_container",
                     "content": course["name"], "fontFamily": "Noto Serif SC", "fontSize": "$font-size-md", "fontWeight": "700"},
                    {
                        "type": "frame", "id": info_row_id, "name": "info-row",
                        "width": "fill_container", "gap": 16, "children": [
                            {"type": "text", "id": dur_id, "name": "duration", "fill": "$--muted-foreground",
                             "content": course["duration"], "fontFamily": "\\$font-family-body", "fontSize": "$font-size-sm", "fontWeight": "normal"},
                            {"type": "text", "id": mode_id, "name": "mode", "fill": "$--muted-foreground",
                             "content": course["mode"], "fontFamily": "\\$font-family-body", "fontSize": "$font-size-sm", "fontWeight": "normal"},
                        ]
                    },
                    {
                        "type": "frame", "id": price_row_id, "name": "price-row",
                        "width": "fill_container", "gap": 8, "alignItems": "center", "children": [
                            {"type": "text", "id": price_id, "name": "price", "fill": "$--foreground",
                             "content": course["price"], "fontFamily": "\\$font-family-body", "fontSize": "$font-size-lg", "fontWeight": "700"},
                            {"type": "text", "id": price_orig_id, "name": "price-orig", "fill": "$--muted-foreground",
                             "content": course["orig_price"], "fontFamily": "\\$font-family-body", "fontSize": "$font-size-sm", "fontWeight": "normal"},
                        ]
                    }
                ]
            }
        ]
    }
    return card

def deep_copy_node(node, id_map):
    """深拷贝节点，递归替换所有 ID"""
    new_node = copy.deepcopy(node)
    old_id = new_node.get("id")
    if old_id:
        new_id = gen_id()
        id_map[old_id] = new_id
        new_node["id"] = new_id
    if new_node.get("ref"):
        old_ref = new_node["ref"]
        new_node["ref"] = gen_id()
        id_map[f"ref_{old_ref}"] = new_node["ref"]
    if "children" in new_node:
        new_children = []
        for child in new_node["children"]:
            new_children.append(deep_copy_node(child, id_map))
        new_node["children"] = new_children
    return new_node

# ── 入口 ─────────────────────────────────────────────

random.seed(42)

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# 找到原 课程体系 页
old_page = None; page_idx = None
for i, c in enumerate(data['children']):
    if c['name'] == '课程体系':
        old_page = c; page_idx = i; break

if not old_page:
    print("ERROR: 找不到课程体系页")
    exit(1)

# 深拷贝
id_map = {}
new_page = deep_copy_node(old_page, id_map)
new_page['name'] = '课程体系-v2'
new_page['id'] = gen_id()
# 放在原页面右侧
new_page['x'] = old_page['x'] + 1920

# 找到拷贝后的 Navbar、课程展示、页脚
new_navbar = None; new_courses = None; new_footer = None
for ch in new_page['children']:
    if 'Navbar' in ch.get('name', ''):
        new_navbar = ch
    elif '课程展示' in ch.get('name', ''):
        new_courses = ch
    elif '页脚' in ch.get('name', ''):
        new_footer = ch

# ── 重建 课程展示 区 ──
# Hero 迷你横幅
hero_title_id = gen_id()
hero_sub_id = gen_id()
hero_id = gen_id()

hero = {
    "type": "frame", "id": hero_id, "name": "hero-mini",
    "width": "fill_container", "height": 240, "fill": "$color-bg-dark",
    "layout": "vertical", "gap": 12, "justifyContent": "center", "alignItems": "center",
    "children": [
        {"type": "text", "id": hero_title_id, "name": "hero-title",
         "fill": "#FFFFFF", "content": "找到适合你的课程",
         "fontFamily": "Noto Serif SC", "fontSize": "$--font-size-h3", "fontWeight": "700",
         "letterSpacing": 2, "textAlign": "center"},
        {"type": "text", "id": hero_sub_id, "name": "hero-subtitle",
         "fill": "#C8DBBC", "content": "体验课 · 私教课 · 小班课，覆盖体态、器械、孕产、康复四大方向",
         "fontFamily": "\\$font-family-body", "fontSize": "$font-size-base", "fontWeight": "normal",
         "textAlign": "center"},
    ]
}

# 标签切换器
tab_exp_id = gen_id(); tab_exp_text_id = gen_id()
tab_reg_id = gen_id(); tab_reg_text_id = gen_id()
tab_container_id = gen_id()

tab_switch = {
    "type": "frame", "id": tab_container_id, "name": "tab-switch",
    "width": "fill_container", "gap": 0, "justifyContent": "center", "padding": [24, 0],
    "children": [
        {   # 体验课 tab — active
            "type": "frame", "id": tab_exp_id, "name": "tab-体验课",
            "fill": "$--primary", "cornerRadius": [12, 0, 0, 12], "padding": [12, 32],
            "justifyContent": "center", "alignItems": "center",
            "children": [
                {"type": "text", "id": tab_exp_text_id, "name": "tab-label",
                 "fill": "$--primary-foreground", "content": "体验课",
                 "fontFamily": "\\$font-family-body", "fontSize": "$font-size-base", "fontWeight": "600"}
            ]
        },
        {   # 正式课 tab — inactive
            "type": "frame", "id": tab_reg_id, "name": "tab-正式课",
            "fill": "$--secondary", "cornerRadius": [0, 12, 12, 0], "padding": [12, 32],
            "justifyContent": "center", "alignItems": "center",
            "children": [
                {"type": "text", "id": tab_reg_text_id, "name": "tab-label",
                 "fill": "$--secondary-foreground", "content": "正式课",
                 "fontFamily": "\\$font-family-body", "fontSize": "$font-size-base", "fontWeight": "500"}
            ]
        }
    ]
}

# 课程网格 — 体验课（默认）: 3 卡片一行
grid_children = []
for course in course_data["体验课"]:
    grid_children.append(build_course_card(course))

grid_id = gen_id()
course_grid = {
    "type": "frame", "id": grid_id, "name": "course-grid",
    "width": "fill_container", "layout": "horizontal", "gap": 24,
    "justifyContent": "center", "padding": [0, 80],
    "children": grid_children
}

# CTA 区
cta_text_id = gen_id(); cta_btn_id = gen_id(); cta_btn_text_id = gen_id()
cta_id = gen_id()

cta_section = {
    "type": "frame", "id": cta_id, "name": "cta-section",
    "width": "fill_container", "fill": "$color-bg-dark",
    "layout": "vertical", "gap": 20, "padding": [60, 80],
    "justifyContent": "center", "alignItems": "center",
    "children": [
        {"type": "text", "id": cta_text_id, "name": "cta-text",
         "fill": "#FFFFFF", "content": "不确定哪门课适合你？",
         "fontFamily": "Noto Serif SC", "fontSize": "$--font-size-h4", "fontWeight": "700",
         "textAlign": "center"},
        {"type": "text", "id": gen_id(), "name": "cta-sub",
         "fill": "#C8DBBC", "content": "预约免费动作评估，导师一对一为你定制方案",
         "fontFamily": "\\$font-family-body", "fontSize": "$font-size-base", "fontWeight": "normal",
         "textAlign": "center"},
        {
            "type": "frame", "id": cta_btn_id, "name": "cta-button",
            "fill": "$--primary", "cornerRadius": 22, "padding": [14, 36],
            "justifyContent": "center", "alignItems": "center",
            "children": [
                {"type": "text", "id": cta_btn_text_id, "name": "cta-btn-text",
                 "fill": "#FFFFFF", "content": "预约免费评估",
                 "fontFamily": "\\$font-family-body", "fontSize": "$font-size-base", "fontWeight": "600"}
            ]
        }
    ]
}

# 把新的课程展示区组装起来
new_courses['name'] = '课程展示-v2'
new_courses['children'] = [hero, tab_switch, course_grid, cta_section]

# ── 写回 ──
data['children'].insert(page_idx + 1, new_page)

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("✅ 已新增 课程体系-v2 页面")
print(f"   页面 ID: {new_page['id']}")
print(f"   位置: x={new_page['x']}")
print(f"   结构: Navbar → Hero(240px) → TabSwitch → Grid(3卡) → CTA → 页脚")
