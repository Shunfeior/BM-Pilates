import json

with open('/Users/imac/Workspace/code/BM-Pilates/BM-Pilates-Design-v1.3.pen') as f:
    data = json.load(f)

# Find the tab ref instance
for c in data['children']:
    if c['name'] == '课程体系-v2':
        page = c
        break

courses_v2 = page['children'][2]
tab_ref = None
for sub in courses_v2['children']:
    if sub.get('id') == 'hOq2L':
        tab_ref = sub
        break

print("=== Tab Ref Instance (hOq2L) ===")
print(json.dumps(tab_ref, indent=2, ensure_ascii=False))

# Recursive find
def find_node(node, target_id):
    if isinstance(node, dict):
        if node.get('id') == target_id:
            return node
        if 'children' in node:
            for child in node['children']:
                r = find_node(child, target_id)
                if r: return r
    return None

tabs = find_node(data, 'bMSIc')
print("\n=== Tabs Component ===")
tab_keys = ['id', 'name', 'type', 'content', 'fill', 'fontSize', 'fontWeight']
for tab_item in tabs.get('children', []):
    info = {k: v for k, v in tab_item.items() if k not in ['children']}
    print(json.dumps(info, ensure_ascii=False))
    for sub in tab_item.get('children', []):
        info2 = {k: v for k, v in sub.items() if k in tab_keys}
        print(f"  -> {json.dumps(info2, ensure_ascii=False)}")
    print()

# Check tab-ref descendants
print("=== Tab Ref descendants ===")
if tab_ref and tab_ref.get('descendants'):
    print(json.dumps(tab_ref['descendants'], indent=2, ensure_ascii=False))
else:
    print("No descendants overrides")

# Check course-grid cards
print("\n=== Course Grid Cards ===")
grid = None
for sub in courses_v2['children']:
    if sub.get('name') == 'course-grid':
        grid = sub
        break

if grid:
    for card in grid.get('children', []):
        name = card.get('name', '')
        ctype = card.get('type', '')
        print(f"  [{card['id']}] {name} ({ctype})")
        if ctype == 'frame' and card.get('children'):
            body = card['children'][1]
            for bchild in body['children']:
                bc_name = bchild.get('name', '')
                if bc_name == 'tag-row':
                    tag_label = bchild['children'][0]['children'][0].get('content', '?')
                    print(f"    tag: {tag_label}")
                elif bchild.get('type') == 'text':
                    print(f"    {bc_name}: {bchild.get('content', '?')}")
                elif bc_name == 'info-row':
                    parts = [ch.get('content', '?') for ch in bchild.get('children', [])]
                    print(f"    info: {' | '.join(parts)}")
                elif bc_name == 'price-row':
                    parts = [ch.get('content', '?') for ch in bchild.get('children', [])]
                    print(f"    price: {' / '.join(parts)}")
