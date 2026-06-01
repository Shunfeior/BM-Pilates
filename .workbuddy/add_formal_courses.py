#!/usr/bin/env python3
"""在课程体系-v2的course-grid中追加6张正式课卡片"""
import json, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(123)

# 正式课数据
formal_courses = [
    {"name": "体态塑形", "price": "¥398", "orig_price": "¥2392", "duration": "60分钟/节", "mode": "私教", "tag": "体态普拉提"},
    {"name": "脊柱侧弯/青少年塑形", "price": "¥258", "orig_price": "¥600", "duration": "60分钟/节", "mode": "私教", "tag": "体态普拉提"},
    {"name": "孕期普拉提", "price": "¥268", "orig_price": "¥658", "duration": "60分钟/节", "mode": "私教", "tag": "孕产普拉提"},
    {"name": "产后/复健/运动辅导", "price": "¥258", "orig_price": "¥680", "duration": "60分钟/节", "mode": "私教", "tag": "康复普拉提"},
    {"name": "内脏筋膜手法课", "price": "¥350", "orig_price": "¥800", "duration": "60分钟/节", "mode": "私教", "tag": "康复普拉提"},
    {"name": "睡眠/压力/神经调节", "price": "¥350", "orig_price": "¥1000", "duration": "60分钟/节", "mode": "私教", "tag": "康复普拉提"},
]

def build_course_card(course):
    img_id = gen_id()
    tag_id = gen_id(); tag_label_id = gen_id()
    title_id = gen_id()
    dur_id = gen_id(); mode_id = gen_id()
    price_id = gen_id(); price_orig_id = gen_id()
    tag_row_id = gen_id(); info_row_id = gen_id(); price_row_id = gen_id()
    body_id = gen_id()
    card_id = gen_id()

    return {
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

# ── Main ──
with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# Find 课程体系-v2 page
for c in data['children']:
    if c['name'] == '课程体系-v2':
        page = c
        break

# Find 课程展示-v2 -> course-grid
courses_v2 = page['children'][2]
grid = None
for sub in courses_v2['children']:
    if sub.get('name') == 'course-grid':
        grid = sub
        break

# Append 6 formal course cards
for course in formal_courses:
    card = build_course_card(course)
    grid['children'].append(card)

# Write back
with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"✅ 已追加 6 张正式课卡片到 course-grid")
print(f"   当前网格共 {len(grid['children'])} 张卡片:")
for i, card in enumerate(grid['children']):
    body = card['children'][1]
    title = body['children'][1]['content']
    price = body['children'][3]['children'][0]['content']
    tag = body['children'][0]['children'][0]['children'][0]['content']
    print(f"   {i+1}. [{tag}] {title} {price}")
