#!/usr/bin/env python3
"""
重写 Q&A 5 个分类变体：
1. 使用与首页 Q&A入口 完全一致的组件结构（bMSIc tabs + 同款 qa-list）
2. theme: Light
3. y 对齐 Q&A入口（首页 y=-2077 + Q&A累计偏移 ≈ -37）
"""
import json, copy, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(20260601)

GAP = 80
PAGE_W = 1440
HOME_X = 7778

# 分类
categories = [
    ("常见问题", list(range(1,12))),
    ("身体问题", [1,2,4,5,6,11]),
    ("专业认证", [7]),
    ("训练效果", [8]),
    ("课程选择", [3,9,10]),
]
all_cat_labels = ["常见问题", "身体问题", "专业认证", "训练效果", "课程选择"]

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# 获取首页 Q&A入口 的完整组件模板
for c in data['children']:
    if c['name'] == '首页':
        home = c
        break

qa_entry = None
for ch in home['children']:
    if ch['name'] == 'Q&A入口':
        qa_entry = ch
        break

# 提取 tabs ref 模板
tabs_ref_template = None
for ch in qa_entry['children']:
    if ch.get('type') == 'ref' and ch.get('ref') == 'bMSIc':
        tabs_ref_template = ch
        break

# 提取 qa-list 和 qa-items 模板
qa_list_template = None
qa_item_expanded_template = None  # qa-item-1 (展开态)
qa_item_collapsed_templates = []  # qa-item-2..11 (折叠态)
for ch in qa_entry['children']:
    if ch.get('name') == 'qa-list':
        qa_list_template = ch
        qa_item_expanded_template = ch['children'][0]  # item 1
        qa_item_collapsed_templates = ch['children'][1:]  # items 2-11
        break

# idx → answer text (from the expanded item and collapsed items that need answers)
# Extract answer for qa-item-1 from expanded template
def get_answer_text(item):
    for ch in item.get('children', []):
        if ch.get('name') == 'qa-body':
            for s2 in ch.get('children', []):
                return s2.get('content', '')
    return ''

idx_to_question = {}
for i, item in enumerate(qa_list_template['children']):
    idx = i + 1  # 1-based
    for ch in item.get('children', []):
        if ch.get('type') == 'text':
            txt = ch.get('content', '')
            if txt:
                idx_to_question[idx] = txt
                break
        elif ch.get('name') == 'qa-header':
            for s2 in ch.get('children', []):
                if s2.get('content'):
                    idx_to_question[idx] = s2.get('content')
                    break

# Answers (same as before)
answers = {
    1: "顺产一般产后6-8周，剖腹产产后8-12周，经医生评估后可开始。建议先从呼吸练习和骨盆底肌训练开始，循序渐进。",
    2: "普拉提对脊柱侧弯有显著改善效果。通过针对性的核心稳定和脊柱三维矫正训练，可以增强脊柱周围肌群力量，改善Cobb角度。BM 有专门针对脊柱侧弯的私教方案，结合北极星体系的方法，为每位学员定制训练计划。",
    3: "完全可以。零基础学员正是私教课最适合的服务对象。导师会从呼吸模式建立开始，逐步带你掌握普拉提六大原则（专注、控制、核心、精准、流畅、呼吸），确保每个动作都在正确的发力模式下完成。",
    4: "颅骶手法课适合偏头痛、慢性头痛、睡眠障碍、焦虑压力大的人群，也适用于颞下颌关节紊乱、运动协调障碍及中枢神经系统紊乱的患者。治疗师通过轻柔的触诊手法调节脑脊液节律，促进身体的自我修复能力。",
    5: "在专业导师指导下，孕期普拉提非常安全且有益。它可以帮助缓解孕期腰背疼痛、改善骨盆稳定性、维持良好体态，还能强化盆底肌为分娩做准备。建议孕12周后开始，并在北极星认证孕产导师指导下进行。",
    6: "骨盆前倾通常由核心无力加髋屈肌紧张引起。普拉提矫正方案包括：强化腹横肌和臀大肌、拉伸髂腰肌和竖脊肌、重建骨盆中立位意识。BM 的体态评估课会先用静态加动态评估确定你的骨盆倾斜角度，再设计针对性方案。",
    7: "BM 教练团队持有国际权威普拉提认证，包括北极星（Polestar Pilates）全器械认证、斯多特（Stott Pilates）认证等。每位导师均经过 300 小时以上的专业培训，并有持续教育学分要求。",
    8: "效果因人而异，但一般规律是：2-3 周感受身体觉知提升、4-6 周出现肉眼可见的体态改善、8-12 周核心力量和柔韧性显著增强。关键是保持每周 2-3 次的规律训练。",
    9: "瑜伽起源于古印度，强调柔韧性、呼吸和冥想；普拉提由 Joseph Pilates 创立，注重核心力量、脊柱健康和肌肉控制。两者互为补充，但普拉提在体态矫正和运动康复方面更专业。",
    10: "体验课是 20-40 分钟的快速入门，包含体态评估加基础动作体验加训练建议。正式课是 60 分钟的系统训练，结合个人目标制定完整方案，每次训练有明确的动作序列和进度跟踪。",
    11: "可以，BM 有专门的孕期普拉提课程。孕期训练可以缓解腰背不适、增强盆底肌力量为顺产做准备、促进产后恢复。建议在北极星认证孕产导师指导下进行。",
}

# Build qa-body node
def make_qa_body(answer_text):
    body_id = gen_id()
    text_id = gen_id()
    return {
        "type": "frame", "id": body_id, "name": "qa-body",
        "width": "fill_container", "layout": "vertical",
        "padding": [0, 24, 20, 24],
        "children": [
            {"type": "text", "id": text_id, "name": "",
             "fill": "$--muted-foreground", "content": answer_text,
             "lineHeight": 1.7, "fontFamily": "\\$font-family-body",
             "fontSize": "$font-size-base", "fontWeight": "normal"}
        ]
    }

# Build tabs ref for specific active category
def make_tabs_ref(active_label):
    """active_label: which category should be highlighted (常见问题/身体问题/...)"""
    ref = copy.deepcopy(tabs_ref_template)
    # Clear all descendants and rebuild
    desc = ref['descendants']
    
    # Map: tab index → (item_id in component, label)
    tab_map = [
        (0, "常见问题"),
        (1, "身体问题"),
        (2, "专业认证"),
        (3, "训练效果"),
        (4, "课程选择"),
    ]
    
    # Tab item IDs in bMSIc component
    tab_item_ids = ["DqiLC", "qfmfl", "YaVv2", "NIQeL", "vnJgC"]
    # Their text IDs
    text_ids = ["SlMDB", "CtIBo", "jk9kZ", "Io5pn", "r3ePw"]
    
    for i, (tab_id, text_id) in enumerate(zip(tab_item_ids, text_ids)):
        is_active = (tab_map[i][1] == active_label)
        
        if is_active:
            desc[tab_id] = {
                "fill": "$--background",
                "effect": {"type": "shadow", "shadowType": "outer", "color": "#0000000f", "offset": {"x": 0, "y": 1}, "blur": 3.5, "spread": -1}
            }
        else:
            desc[tab_id] = {"fill": None, "effect": None}
        
        desc[text_id] = {"content": tab_map[i][1]}
    
    # Hide 6th tab
    desc["THlzC"] = {"enabled": False}
    
    return ref

# Build qa-item (expanded) using homepage's qa-item-1 structure as template
def make_qa_item_expanded(idx):
    q_template = idx_to_question.get(idx, "?")
    a_text = answers.get(idx, "")
    
    # Clone qa-header from expanded template
    header_id = gen_id()
    q_text_id = gen_id()
    icon_id = gen_id()
    
    header = {
        "type": "frame", "id": header_id, "name": "qa-header",
        "width": "fill_container", "padding": [20, 24],
        "children": [
            {"type": "text", "id": q_text_id, "name": "",
             "fill": "$--foreground", "content": q_template,
             "fontFamily": "Noto Serif SC", "fontSize": 18, "fontWeight": "600"},
            {"type": "text", "id": icon_id, "name": "icon",
             "fill": "$--foreground", "content": "−", "fontSize": 14}
        ]
    }
    
    body = make_qa_body(a_text)
    
    item = {
        "type": "frame", "id": gen_id(), "name": f"qa-item-{idx}",
        "width": "fill_container",
        "fill": {"type": "color", "color": "$--background", "enabled": False},
        "stroke": "$--border",
        "strokeWidth": {"bottom": 1},
        "strokeAlignment": "inner",
        "effect": {"type": "shadow", "shadowType": "outer", "enabled": False,
                   "color": "#0000000D", "offset": {"x": 0, "y": 2}, "blur": 8},
        "layout": "vertical",
        "children": [header, body]
    }
    return item

# 计算 Q&A入口 的近似 y 偏移
qa_y_offset = 0
for ch in home['children']:
    if ch['name'] == 'Q&A入口':
        break
    h = ch.get('height', 0)
    if isinstance(h, (int, float)) and h > 0:
        qa_y_offset += h
    elif isinstance(h, str) and 'fit_content' in str(h):
        # Extract min value from fit_content(N)
        import re
        m = re.search(r'(\d+)', str(h))
        if m:
            qa_y_offset += int(m.group(1))

qa_abs_y = home['y'] + qa_y_offset  # approximate
print(f"Q&A入口 预估绝对 y: {home['y']} + {qa_y_offset} = {qa_abs_y}")

# 删除旧变体
data['children'] = [c for c in data['children'] if not c['name'].startswith('Q&A-') or c['name'] == 'Q&A-v1']

# 构建 5 个新变体
variants = []
for i, (cat_label, indices) in enumerate(categories):
    tabs = make_tabs_ref(cat_label)
    qa_items = [make_qa_item_expanded(idx) for idx in indices]
    qa_list = {
        "type": "frame", "id": gen_id(), "name": "qa-list",
        "width": "fill_container", "layout": "vertical", "gap": 0,
        "padding": [0, 80],
        "children": qa_items
    }
    
    variant = {
        "type": "frame",
        "id": gen_id(),
        "name": f"Q&A-{cat_label}全展开",
        "x": HOME_X + PAGE_W + GAP + (PAGE_W + GAP) * i,
        "y": qa_abs_y,  # 对齐 Q&A入口
        "width": PAGE_W,
        "theme": {"Mode": "Light"},
        "fill": "$--background",
        "layout": "vertical",
        "children": [tabs, qa_list]
    }
    variants.append(variant)
    print(f"  Q&A-{cat_label}全展开: x={variant['x']}, y={variant['y']}, {len(indices)}条")

data['children'].extend(variants)

# 保存
with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n✅ 5 个变体重建完成（theme=Light, 组件与首页一致, y={qa_abs_y}）")
