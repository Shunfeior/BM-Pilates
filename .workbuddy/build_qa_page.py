#!/usr/bin/env python3
"""
构建 Q&A 子页面（普拉提百科）
结构：Navbar → Hero迷你横幅 → Tabs分类 → Q&A手风琴列表 → 提交问题卡片 → CTA深色区 → 页脚
"""
import json, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(20250631)

# Q&A 数据（11条，对应 GEO 分类）
qa_data = [
    {"q": "产后多久可以开始练普拉提？", "a": "顺产一般产后6-8周，剖腹产产后8-12周，经医生评估后可开始。建议先从呼吸练习和骨盆底肌训练开始，循序渐进。每位产后妈妈的身体恢复节奏不同，我们会在首次评估中为你制定个性化方案，确保安全有效。", "cat": "身体问题"},
    {"q": "普拉提能改善脊柱侧弯吗？", "a": "普拉提对脊柱侧弯有显著改善效果。通过针对性的核心稳定和脊柱矫正训练，可以增强脊柱周围肌肉力量，改善体态。建议配合专业评估，制定个性化训练计划。", "cat": "身体问题"},
    {"q": "零基础可以直接上私教课吗？", "a": "完全可以。私教课最大的优势就是可以根据你的身体状况和目标量身定制。教练会从基础动作开始，逐步带你进入普拉提的世界，确保安全有效。", "cat": "课程选择"},
    {"q": "长期久坐腰痛，普拉提有用吗？", "a": "非常有用。普拉提专门针对核心肌群和脊柱健康设计，通过深层肌肉的激活和脊柱的正确排列，可以有效缓解久坐导致的腰痛问题。", "cat": "身体问题"},
    {"q": "骨盆前倾怎么通过普拉提矫正？", "a": "骨盆前倾通常与核心肌群无力、髋屈肌紧张有关。普拉提通过强化核心、拉伸髋屈肌、调整骨盆位置的综合训练，可以有效改善骨盆前倾。", "cat": "身体问题"},
    {"q": "BM的教练有哪些资质认证？", "a": "BM教练均持有国际权威普拉提认证，包括北极星（Polestar）、斯多特（Stott）等国际体系认证。每位教练都有丰富的教学经验和持续的专业进修。", "cat": "专业认证"},
    {"q": "什么是北极星普拉提体系？", "a": "北极星（Polestar）是全球领先的普拉提教育机构，以科学的运动康复理念著称。北极星体系强调精准的动作控制和个性化方案，特别适合有康复需求的人群。", "cat": "专业认证"},
    {"q": "练普拉提多久能看到效果？", "a": "一般坚持练习4-6周就能感受到身体变化，如核心力量增强、体态改善、疼痛缓解等。但普拉提是一个循序渐进的过程，建议保持长期规律的练习习惯。", "cat": "训练效果"},
    {"q": "普拉提和瑜伽有什么区别？", "a": "普拉提更注重核心力量和身体控制，强调精准的动作执行；瑜伽更侧重于柔韧性、呼吸和冥想。普拉提通常对康复和体态矫正效果更明显。", "cat": "课程选择"},
    {"q": "体验课和正式课有什么区别？", "a": "体验课侧重于让你了解普拉提的基本理念和工作室环境，时间较短；正式课则是系统化的训练，根据你的目标制定完整方案，包含全面的评估和跟进。", "cat": "课程选择"},
    {"q": "孕期可以练普拉提吗？", "a": "可以。孕期普拉提是安全的，且对缓解腰背疼痛、改善分娩条件有帮助。但需要在专业教练指导下进行，避免仰卧位和过度伸展的动作。", "cat": "身体问题"},
]

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# 找一个 Navbar 模板（从 课程体系-v2 复制）
for c in data['children']:
    if c['name'] == '课程体系-v2':
        template_page = c
        break

template_navbar = template_page['children'][0]

# 深拷贝 Navbar
def deep_copy(obj):
    if isinstance(obj, dict):
        new_obj = {}
        for k, v in obj.items():
            if k == 'id':
                new_obj[k] = gen_id()
            elif k == 'ref':
                new_obj[k] = gen_id()
            elif k == 'children':
                new_obj[k] = [deep_copy(child) for child in v]
            else:
                new_obj[k] = v
        return new_obj
    return obj

navbar = deep_copy(template_navbar)

# 构建页面
page_id = gen_id()
page = {
    "type": "frame",
    "id": page_id,
    "name": "Q&A-v1",
    "x": 13259,  # 课程体系-v2 右侧 (11319 + 1920)
    "y": -2077,
    "width": 1440,
    "fill": "$--background",
    "layout": "vertical",
    "children": [navbar]
}

# 1. Hero 迷你横幅
hero_title_id = gen_id()
hero_sub_id = gen_id()
search_frame_id = gen_id()
search_icon_id = gen_id()
search_placeholder_id = gen_id()

hero = {
    "type": "frame",
    "id": gen_id(),
    "name": "qa-hero",
    "width": "fill_container",
    "layout": "vertical",
    "gap": 16,
    "padding": [80, 80, 60, 80],
    "alignItems": "center",
    "children": [
        {"type": "text", "id": gen_id(), "name": "qa-label", "fill": "$--accent", "content": "Q & A", "fontFamily": "Geist", "fontSize": 14, "fontWeight": "600", "letterSpacing": 2},
        {"type": "text", "id": hero_title_id, "name": "qa-title", "fill": "$--foreground", "content": "普拉提百科", "fontFamily": "Noto Serif SC", "fontSize": "$--font-size-h2", "fontWeight": "700"},
        {"type": "text", "id": hero_sub_id, "name": "qa-subtitle", "fill": "$--muted-foreground", "content": "关于身体，你想知道的都在这里", "fontFamily": "\\$font-family-body", "fontSize": "$font-size-base", "fontWeight": "normal"},
        {
            "type": "frame", "id": search_frame_id, "name": "search-box",
            "width": 600, "height": 48, "fill": "$--card", "cornerRadius": 24,
            "stroke": "$--border", "strokeWidth": 1, "padding": [0, 24],
            "gap": 12, "alignItems": "center",
            "children": [
                {"type": "text", "id": search_icon_id, "name": "search-icon", "fill": "$--muted-foreground", "content": "🔍", "fontSize": 16},
                {"type": "text", "id": search_placeholder_id, "name": "placeholder", "fill": "$--muted-foreground", "content": "产后恢复、脊柱侧弯、课程价格...", "fontFamily": "\\$font-family-body", "fontSize": 14}
            ]
        }
    ]
}
page['children'].append(hero)

# 2. Tabs 分类（全部/身体问题/专业认证/训练效果/课程选择）
tab_container_id = gen_id()
categories = ["全部", "身体问题", "专业认证", "训练效果", "课程选择"]
tab_children = []
for i, cat in enumerate(categories):
    is_active = (i == 0)
    tab_id = gen_id()
    tab_text_id = gen_id()
    tab_children.append({
        "type": "frame", "id": tab_id, "name": f"tab-{cat}",
        "fill": "$--primary" if is_active else "$--secondary",
        "cornerRadius": 20, "padding": [8, 20],
        "justifyContent": "center", "alignItems": "center",
        "children": [
            {"type": "text", "id": tab_text_id, "name": "tab-label",
             "fill": "$--primary-foreground" if is_active else "$--secondary-foreground",
             "content": cat, "fontFamily": "\\$font-family-body", "fontSize": 14, "fontWeight": "500"}
        ]
    })

tabs = {
    "type": "frame", "id": tab_container_id, "name": "qa-tabs",
    "width": "fill_container", "gap": 12, "justifyContent": "center",
    "padding": [0, 80, 40, 80],
    "children": tab_children
}
page['children'].append(tabs)

# 3. Q&A 手风琴列表
qa_list_id = gen_id()
qa_items = []
for i, qa in enumerate(qa_data):
    item_id = gen_id()
    q_id = gen_id()
    a_id = gen_id()
    
    # 展开状态只有第一条
    is_expanded = (i == 0)
    
    qa_item = {
        "type": "frame", "id": item_id, "name": f"qa-item-{i+1}",
        "width": "fill_container", "layout": "vertical",
        "stroke": "$--border", "strokeWidth": 1, "strokeAlignment": "inner",
        "padding": [20, 24], "gap": 16 if is_expanded else 0,
        "children": [
            {"type": "text", "id": q_id, "name": "question",
             "fill": "$--foreground", "content": qa['q'],
             "fontFamily": "Noto Serif SC", "fontSize": 18, "fontWeight": "600"}
        ]
    }
    
    if is_expanded:
        qa_item['children'].append({
            "type": "text", "id": a_id, "name": "answer",
            "fill": "$--muted-foreground", "content": qa['a'],
            "fontFamily": "\\$font-family-body", "fontSize": 14, "fontWeight": "normal",
            "lineHeight": 1.7
        })
    
    qa_items.append(qa_item)

qa_list = {
    "type": "frame", "id": qa_list_id, "name": "qa-list",
    "width": "fill_container", "layout": "vertical",
    "padding": [0, 80, 60, 80], "gap": 0,
    "children": qa_items
}
page['children'].append(qa_list)

# 4. 提交问题卡片
form_card_id = gen_id()
form_title_id = gen_id()
form_sub_id = gen_id()
input_nickname_id = gen_id()
input_question_id = gen_id()
btn_submit_id = gen_id()
btn_text_id = gen_id()

form_card = {
    "type": "frame", "id": form_card_id, "name": "qa-form-card",
    "width": "fill_container", "fill": "$--card",
    "cornerRadius": 16, "padding": 40,
    "layout": "vertical", "gap": 20,
    "children": [
        {"type": "text", "id": form_title_id, "name": "form-title",
         "fill": "$--foreground", "content": "没找到你想问的？",
         "fontFamily": "Noto Serif SC", "fontSize": 24, "fontWeight": "700"},
        {"type": "text", "id": form_sub_id, "name": "form-subtitle",
         "fill": "$--muted-foreground", "content": "留下你的问题，我们的导师会在24小时内为你解答",
         "fontFamily": "\\$font-family-body", "fontSize": 14},
        {
            "type": "frame", "id": input_nickname_id, "name": "input-nickname",
            "width": "fill_container", "height": 44, "fill": "$--background",
            "cornerRadius": 8, "padding": [0, 16],
            "children": [
                {"type": "text", "id": gen_id(), "name": "placeholder",
                 "fill": "$--muted-foreground", "content": "你的昵称（选填）",
                 "fontFamily": "\\$font-family-body", "fontSize": 14}
            ]
        },
        {
            "type": "frame", "id": input_question_id, "name": "input-question",
            "width": "fill_container", "height": 120, "fill": "$--background",
            "cornerRadius": 8, "padding": 16,
            "children": [
                {"type": "text", "id": gen_id(), "name": "placeholder",
                 "fill": "$--muted-foreground", "content": "输入你的问题...",
                 "fontFamily": "\\$font-family-body", "fontSize": 14}
            ]
        },
        {
            "type": "frame", "id": btn_submit_id, "name": "btn-submit",
            "width": "hug_contents", "fill": "$--ring", "cornerRadius": 22,
            "padding": [12, 32], "justifyContent": "center", "alignItems": "center",
            "children": [
                {"type": "text", "id": btn_text_id, "name": "btn-text",
                 "fill": "#FFFFFF", "content": "提交问题",
                 "fontFamily": "\\$font-family-body", "fontSize": 14, "fontWeight": "600"}
            ]
        }
    ]
}
page['children'].append(form_card)

# 5. 底部 CTA（深色背景）
cta_id = gen_id()
cta_title_id = gen_id()
cta_sub_id = gen_id()
cta_btn_id = gen_id()
cta_btn_text_id = gen_id()

cta_section = {
    "type": "frame", "id": cta_id, "name": "qa-cta",
    "width": "fill_container", "fill": "$color-bg-dark",
    "layout": "vertical", "gap": 16, "padding": [60, 80],
    "alignItems": "center",
    "children": [
        {"type": "text", "id": cta_title_id, "name": "cta-title",
         "fill": "#FFFFFF", "content": "还有疑问？直接添加顾问聊聊",
         "fontFamily": "Noto Serif SC", "fontSize": "$--font-size-h3", "fontWeight": "700"},
        {"type": "text", "id": cta_sub_id, "name": "cta-subtitle",
         "fill": "#C8DBBC", "content": "添加微信，一对一解答你的所有问题，帮你找到最适合的课程",
         "fontFamily": "\\$font-family-body", "fontSize": 14, "textAlign": "center"},
        {
            "type": "frame", "id": cta_btn_id, "name": "cta-btn",
            "width": "hug_contents", "fill": "$--primary", "cornerRadius": 24,
            "padding": [14, 32], "justifyContent": "center", "alignItems": "center",
            "children": [
                {"type": "text", "id": cta_btn_text_id, "name": "cta-btn-text",
                 "fill": "#FFFFFF", "content": "添加微信咨询",
                 "fontFamily": "\\$font-family-body", "fontSize": 14, "fontWeight": "600"}
            ]
        }
    ]
}
page['children'].append(cta_section)

# 6. 页脚（从模板复制）
for sub in template_page['children']:
    if '页脚' in sub.get('name', ''):
        footer_template = sub
        break

footer = deep_copy(footer_template)
page['children'].append(footer)

# 添加页面到数据
data['children'].append(page)

# 保存
with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("✅ Q&A-v1 页面创建完成")
print(f"   位置: x={page['x']}, y={page['y']}")
print(f"   结构: Navbar → Hero(标题+搜索) → Tabs(5分类) → Q&A列表(11条) → 表单卡片 → CTA深色 → 页脚")
print(f"   尺寸: {page['width']}px")
