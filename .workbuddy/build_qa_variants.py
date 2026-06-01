#!/usr/bin/env python3
"""
为 首页 Q&A 的 5 个分类各建一个全展开副本（带 tab 状态）
"""
import json, copy, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(20260531)

# 分类定义 + 对应问答序号（1-based）
categories = [
    ("全部",     list(range(1,12))),
    ("身体问题", [1,2,4,5,6,11]),
    ("专业认证", [7]),
    ("训练效果", [8]),
    ("课程选择", [3,9,10]),
]
all_cats = [c[0] for c in categories]

GAP = 80
PAGE_W = 1440
HOME_X = 7778
SLOT = PAGE_W + GAP  # 每个模块占用的水平空间

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# 从现有 Q&A-全展开状态 提取每条问答的完整数据
expanded = None
for c in data['children']:
    if c['name'] == 'Q&A-全展开状态':
        expanded = c
        break

qa_list = expanded['children'][0]  # qa-list-expanded
qa_templates = {}  # 1-based index → (question_frame, answer_frame)
for i, item in enumerate(qa_list['children']):
    idx = i + 1
    q_part = None
    a_part = None
    for ch in item.get('children', []):
        if ch.get('type') == 'text' and '?' in ch.get('content', ''):
            q_part = ch
        elif ch.get('name') == 'qa-header':
            for s2 in ch.get('children', []):
                if s2.get('content'):
                    q_part = s2
        if ch.get('name') == 'qa-body':
            a_part = ch
    qa_templates[idx] = (q_part, a_part)

# 构建单个分类的 Q&A 全展开模块
def build_variant(cat_name, active_cat, item_indices):
    """cat_name: 模块名, active_cat: 哪个分类 active, item_indices: 哪些条"""
    
    # Tabs bar
    tab_children = []
    for cat in all_cats:
        is_active = (cat == active_cat)
        tab_id = gen_id()
        label_id = gen_id()
        tab_children.append({
            "type": "frame", "id": tab_id, "name": f"tab-{cat}",
            "fill": "$--primary" if is_active else "$--secondary",
            "cornerRadius": 20, "padding": [8, 20],
            "justifyContent": "center", "alignItems": "center",
            "children": [
                {"type": "text", "id": label_id, "name": "label",
                 "fill": "$--primary-foreground" if is_active else "$--secondary-foreground",
                 "content": cat, "fontFamily": "\\$font-family-body", "fontSize": 14, "fontWeight": "500"}
            ]
        })
    
    tabs_frame = {
        "type": "frame", "id": gen_id(), "name": "qa-tabs",
        "width": "fill_container", "gap": 12, "justifyContent": "center",
        "padding": [20, 0, 20, 0],
        "children": tab_children
    }
    
    # Q&A items（全展开）
    qa_items = []
    for idx in item_indices:
        q_part, a_part = qa_templates[idx]
        item_id = gen_id()
        
        item_frame = {
            "type": "frame", "id": item_id, "name": f"qa-item-{idx}",
            "width": "fill_container", "layout": "vertical",
            "stroke": "$--border", "strokeWidth": 1, "strokeAlignment": "inner",
            "padding": [20, 24], "gap": 12,
            "children": [
                copy.deepcopy(q_part) if q_part else {"type": "text", "id": gen_id(), "content": "?"}
            ]
        }
        
        if a_part:
            item_frame['children'].append(copy.deepcopy(a_part))
        
        qa_items.append(item_frame)
    
    qa_list_frame = {
        "type": "frame", "id": gen_id(), "name": "qa-list",
        "width": "fill_container", "layout": "vertical", "gap": 0,
        "children": qa_items
    }
    
    # 组装模块
    module = {
        "type": "frame",
        "id": gen_id(),
        "name": f"Q&A-{active_cat}全展开",
        "width": PAGE_W,
        "layout": "vertical",
        "fill": "$--background",
        "children": [tabs_frame, qa_list_frame]
    }
    return module

# 删除旧的 Q&A-全展开状态
data['children'] = [c for c in data['children'] if c['name'] != 'Q&A-全展开状态']

# 构建 5 个新变体，放在首页右侧
variants = []
for i, (cat_name, indices) in enumerate(categories):
    variant = build_variant(cat_name, cat_name, indices)
    variant['x'] = HOME_X + SLOT * (i + 1)  # 首页之后
    variant['y'] = -2077
    variants.append(variant)
    item_count = len(indices)
    print(f"  Q&A-{cat_name}全展开: x={variant['x']}, y={variant['y']}, {item_count}条")

data['children'].extend(variants)

# 移位后续模块（课程体系、课程体系-v2、课程展示-正式课、Q&A-v1）
shift_start = HOME_X + SLOT * (len(categories) + 1)  # 5个变体之后的起始位置
shift_items = ['课程体系', '课程体系-v2', '课程展示-正式课', 'Q&A-v1']
for i, name in enumerate(shift_items):
    for c in data['children']:
        if c['name'] == name:
            old_x = c['x']
            c['x'] = shift_start + SLOT * i
            print(f"  移位: {name} ({old_x} → {c['x']})")
            break

# 保存
with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n✅ 5 个 Q&A 变体已创建")
print(f"   首页右侧: {' | '.join([v['name'] for v in variants])}")
