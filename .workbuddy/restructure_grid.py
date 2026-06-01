#!/usr/bin/env python3
"""Restructure course-grid into 3 rows of 3 cards (体验课 1行 + 正式课 2行)"""
import json, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(456)

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

for c in data['children']:
    if c['name'] == '课程体系-v2':
        page = c
        break

for sub in page['children'][2]['children']:
    if sub.get('name') == 'course-grid':
        grid = sub
        break

cards = grid['children']

# Group into 3 rows
row1_cards = cards[0:3]   # 体验课
row2_cards = cards[3:6]   # 正式课 row 1
row3_cards = cards[6:9]   # 正式课 row 2

# Build row frames
rows = []
for row_name, row_cards in [("grid-row-1", row1_cards), ("grid-row-2", row2_cards), ("grid-row-3", row3_cards)]:
    row_frame = {
        "type": "frame",
        "id": gen_id(),
        "name": row_name,
        "width": "fill_container",
        "gap": 24,
        "justifyContent": "center",
        "children": row_cards
    }
    rows.append(row_frame)

# Restructure grid: vertical layout with 3 rows + section labels
grid['layout'] = "vertical"
grid['gap'] = 48
grid['children'] = [
    # Row 1: 体验课
    {
        "type": "frame", "id": gen_id(), "name": "section-体验课",
        "width": "fill_container", "layout": "vertical", "gap": 16,
        "children": rows[0]['children']
    },
    # Divider/label for 正式课
    {
        "type": "frame", "id": gen_id(), "name": "section-正式课",
        "width": "fill_container", "layout": "vertical", "gap": 24,
        "children": [
            # Row 2
            {
                "type": "frame", "id": gen_id(), "name": "grid-row-2",
                "width": "fill_container", "gap": 24, "justifyContent": "center",
                "children": row2_cards
            },
            # Row 3
            {
                "type": "frame", "id": gen_id(), "name": "grid-row-3",
                "width": "fill_container", "gap": 24, "justifyContent": "center",
                "children": row3_cards
            }
        ]
    }
]

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("✅ 网格已重组为 3 行结构:")
print("   section-体验课: 3 cards (全身评估, 入门私教, 器械体验)")
print("   section-正式课:")
print("     row 1: 3 cards (体态塑形, 脊柱侧弯, 孕期普拉提)")
print("     row 2: 3 cards (产后复健, 内脏筋膜, 睡眠减压)")
