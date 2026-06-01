#!/usr/bin/env python3
"""
首页 Q&A区域：深拷贝 qa-list，补充全部缺失答案，放置画布外
"""
import json, copy, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(20260531)

# 完整答案
answers = {
    2: "普拉提对脊柱侧弯有显著改善效果。通过针对性的核心稳定和脊柱三维矫正训练，可以增强脊柱周围肌群力量，改善Cobb角度。BM 有专门针对脊柱侧弯的私教方案，结合北极星体系的方法，为每位学员定制训练计划。",
    3: "完全可以。零基础学员正是私教课最适合的服务对象。导师会从呼吸模式建立开始，逐步带你掌握普拉提六大原则（专注、控制、核心、精准、流畅、呼吸），确保每个动作都在正确的发力模式下完成，安全且高效。",
    4: "颅骶手法课适合偏头痛、慢性头痛、睡眠障碍、焦虑压力大的人群，也适用于颞下颌关节紊乱、运动协调障碍及中枢神经系统紊乱的患者。治疗师通过轻柔的触诊手法调节脑脊液节律，促进身体的自我修复能力。",
    5: "在专业导师指导下，孕期普拉提非常安全且有益。它可以帮助缓解孕期腰背疼痛、改善骨盆稳定性、维持良好体态，还能强化盆底肌为分娩做准备。建议孕12周后开始，并在北极星认证孕产导师指导下进行。",
    6: "骨盆前倾通常由核心无力加髋屈肌紧张引起。普拉提矫正方案包括：强化腹横肌和臀大肌、拉伸髂腰肌和竖脊肌、重建骨盆中立位意识。BM 的体态评估课会先用静态加动态评估确定你的骨盆倾斜角度，再设计针对性方案。",
    7: "BM 教练团队持有国际权威普拉提认证，包括北极星（Polestar Pilates）全器械认证、斯多特（Stott Pilates）认证等。每位导师均经过 300 小时以上的专业培训，并有持续教育学分要求，确保教学方法始终处于行业前沿。",
    8: "效果因人而异，但一般规律是：2-3 周感受身体觉知提升、4-6 周出现肉眼可见的体态改善、8-12 周核心力量和柔韧性显著增强。关键是保持每周 2-3 次的规律训练。BM 会在首次评估时为你设定可量化的阶段性目标。",
    9: "瑜伽起源于古印度，强调柔韧性、呼吸和冥想；普拉提由 Joseph Pilates 创立，注重核心力量、脊柱健康和肌肉控制。简单说：瑜伽让你变柔软，普拉提让你变强大。两者互为补充，但普拉提在体态矫正和运动康复方面更专业。",
    10: "体验课是 20-40 分钟的快速入门，包含体态评估加基础动作体验加训练建议，让你了解普拉提是否适合你。正式课是 60 分钟的系统训练，结合个人目标（塑形、康复、备孕等）制定完整方案，每次训练有明确的动作序列和进度跟踪。",
    11: "可以，BM 有专门的孕期普拉提课程。孕期训练可以缓解腰背不适、增强盆底肌力量为顺产做准备、促进产后恢复。但需注意：避免仰卧动作、避免过度伸展、配合呼吸节奏。建议在北极星认证孕产导师指导下进行。",
}

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# 找到首页的 qa-list
for c in data['children']:
    if c['name'] == '首页':
        home = c
        break

qa_entry = None
for ch in home['children']:
    if ch['name'] == 'Q&A入口':
        qa_entry = ch
        break

qa_list = None
for ch in qa_entry['children']:
    if ch.get('name') == 'qa-list':
        qa_list = ch
        break

qa_header = None
for ch in qa_entry['children']:
    if ch.get('name') == 'qa-header':
        qa_header = ch
        break

# Deep copy the entire qa_list
def deep_copy_id(obj):
    if isinstance(obj, dict):
        new_obj = {}
        for k, v in obj.items():
            if k == 'id':
                new_obj[k] = gen_id()
            elif k == 'children':
                new_obj[k] = [deep_copy_id(ch) for ch in v]
            else:
                new_obj[k] = v
        return new_obj
    elif isinstance(obj, list):
        return [deep_copy_id(item) for item in obj]
    return obj

expanded_list = deep_copy_id(qa_list)
expanded_list['name'] = 'qa-list-expanded'

# Add answer to each collapsed item (index 2-11)
for i, item in enumerate(expanded_list['children']):
    idx = i + 1  # 1-based
    if idx in answers:
        # Check if item already has a qa-body (has answer)
        has_body = any(ch.get('name') == 'qa-body' for ch in item.get('children', []))
        if has_body:
            continue
        
        # Add qa-body with answer text, modeled on qa-item-1 structure
        qa_body_id = gen_id()
        answer_id = gen_id()
        
        qa_body = {
            "type": "frame",
            "id": qa_body_id,
            "name": "qa-body",
            "width": "fill_container",
            "padding": [0, 0, 0, 0],
            "children": [
                {
                    "type": "text",
                    "id": answer_id,
                    "name": "answer",
                    "fill": "$--muted-foreground",
                    "textGrowth": "fixed-width",
                    "width": "fill_container",
                    "content": answers[idx],
                    "fontFamily": "\\$font-family-body",
                    "fontSize": 14,
                    "fontWeight": "normal",
                    "lineHeight": 1.7
                }
            ]
        }
        
        # Set item layout to vertical and add gap
        item['layout'] = "vertical"
        item['gap'] = 12
        item['children'].append(qa_body)
        print(f"  ✓ qa-item-{idx}: 已添加答案")

# 创建独立顶层模块（画布外）
expanded_module = {
    "type": "frame",
    "id": gen_id(),
    "name": "Q&A-全展开状态",
    "x": qa_entry['x'] if qa_entry.get('x') else 7778,
    "y": 1000,  # 画布外
    "width": "fill_container",
    "layout": "vertical",
    "children": [expanded_list]
}

data['children'].append(expanded_module)

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print(f"\n✅ 首页 Q&A 原列表不动")
print(f"✅ 新增 'Q&A-全展开状态' 模块（画布外 y=1000），11 条全部含答案")
print(f"   答案覆盖: 第2-11条（共10条）")
