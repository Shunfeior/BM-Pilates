#!/usr/bin/env python3
"""Restore 课程体系-v2 grid to 体验课-only (3 cards). The 正式课 copy is outside the canvas."""
import json, random, string

def gen_id(length=6):
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(length))

random.seed(999)

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# Find 课程体系-v2 page
for c in data['children']:
    if c['name'] == '课程体系-v2':
        page = c
        break

# Find 课程展示-v2 -> course-grid
courses_v2 = None
for ch in page['children']:
    if '课程展示' in ch.get('name', '') and '正式课' not in ch.get('name', ''):
        courses_v2 = ch
        break

for sub in courses_v2['children']:
    if sub.get('name', '').startswith('course-grid') and 'formal' not in sub.get('name', ''):
        grid = sub
        break

print(f"Current grid children: {len(grid['children'])}")
for section in grid['children']:
    print(f"  {section['name']}: {len(section.get('children',[]))} children")

# Now fix: keep only section-体验课, remove section-正式课
# Also remove the section wrapper - just keep cards directly in grid
# Find all 3 体验课 cards
exp_cards = []
for section in grid['children']:
    if '体验课' in section['name']:
        exp_cards = section['children'][:]  # copy the 3 card objects

# Reset grid: horizontal layout, 3 cards directly
grid['layout'] = "horizontal"
grid.pop('gap', None)
grid['gap'] = 24
# Remove section-specific keys and restore original grid structure
grid['children'] = [
    {"type": "frame", "id": gen_id(), "name": "course-row-1", "width": "fill_container", "gap": 24, "justifyContent": "center",
     "children": exp_cards}
]

print(f"\nRestored grid: {len(grid['children'])} row, {len(exp_cards)} cards")
for card in exp_cards:
    body = card['children'][1]
    title = body['children'][1]['content']
    price = body['children'][3]['children'][0]['content']
    print(f"  - {title} {price}")

# Now also verify the formal copy
print("\n=== Items outside canvas ===")
for c in data['children']:
    if c.get('y', -9999) > 0:  # y > 0 means outside canvas area
        print(f"\n[{c['id']}] {c['name']} (x={c['x']}, y={c['y']}, {len(c['children'])} children)")
        for sub in c['children']:
            sname = sub.get('name', '')
            stype = sub.get('type', '')
            ssub = len(sub.get('children', []))
            print(f"  [{sub['id']}] {sname} ({stype}, {ssub} sub)")
            if 'course-grid' in sname:
                for row in sub['children']:
                    rname = row.get('name', '')
                    cc = len(row.get('children', []))
                    print(f"    [{row['id']}] {rname} ({cc} cards)")

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

print("\n✅ Done: 课程体系-v2 = 体验课(3卡), 画布外 = 正式课(6卡)")
