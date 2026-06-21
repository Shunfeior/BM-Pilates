"""
Phase 1: Optimize Q&A-v2 and Q&A-v2-空状态
  1. Pagination: keep single row, group into page-nav + page-info
  2. Empty CTA: swap button styles
  3. Tag chips: remove count badges
"""
import json, shutil, os

PEN = os.path.join(os.path.dirname(__file__), '..', '..', 'design', 'BM-Pilates-Design-v1.3.pen')
BAK = PEN + '.bak.phase1'

def find(children, tid):
    for c in children:
        if c.get('id') == tid: return c
        r = find(c.get('children', []), tid)
        if r: return r
    return None

def find_parent(children, tid, parent=None):
    for c in children:
        if c.get('id') == tid: return parent
        r = find_parent(c.get('children', []), tid, c)
        if r: return r
    return None

shutil.copy2(PEN, BAK)
print(f"Backup: {BAK}")

with open(PEN) as f:
    data = json.load(f)

TWO_DASH = '--'  # for $--variable references

# === 1. Pagination: keep single row, group visually ===
p = find(data['children'], '85eUye')
if p:
    kids = list(p['children'])
    
    nav_ids = ['mWxUwd', 'OEdPXo', '7F2Gm1', 'LMv1tD', 'kzGQ6V', 'WrRGzP', 'rkh3RN']
    info_ids = ['tCp29s', 'LK7F2G']
    
    nav = [c for c in kids if c['id'] in nav_ids]
    info = [c for c in kids if c['id'] in info_ids]
    
    # Add dot separator before LK7F2G in info group
    info.insert(1, {
        'type': 'text', 'id': 'pgdot-01',
        'content': '\u00b7',  # middle dot ·
        'fill': f'${TWO_DASH}muted-foreground',
        'fontSize': f'${TWO_DASH}font{TWO_DASH}size-caption',
        'fontFamily': 'Inter', 'fontWeight': 'normal',
    })
    
    p['layout'] = 'horizontal'
    p['gap'] = 0
    p['children'] = [
        {'type': 'frame', 'id': 'pgn-01', 'name': 'page-nav', 'layout': 'horizontal', 'gap': 4, 'children': nav},
        {'type': 'frame', 'id': 'pgi-01', 'name': 'page-info', 'layout': 'horizontal', 'gap': 8, 'children': info},
    ]
    print("1. Pagination: grouped into [page-nav] + [page-info] in single row")

# === 2. Empty CTA swap ===
bc = find(data['children'], '2z9hQZ')  # 清除筛选
bs = find(data['children'], 'Hx2pt1')  # 提交问题
if bc and bs:
    bc['fill'] = 'transparent'
    bc['stroke'] = f'${TWO_DASH}primary'
    bc['strokeWidth'] = 1.5
    
    bs['fill'] = f'${TWO_DASH}primary'
    if 'stroke' in bs: del bs['stroke']
    if 'strokeWidth' in bs: del bs['strokeWidth']
    print("2. Empty CTA: 清除筛选->outline, 提交问题->filled")

# === 3. Remove tag count badges ===
tag_badge_ids = ['owY70z', 'gQEs98', 'qC9Hxg', '5ENMDi', 'ktF2dE', 'OyqDle']
for bid in tag_badge_ids:
    parent = find_parent(data['children'], bid)
    if parent:
        parent['children'] = [c for c in parent['children'] if c.get('id') != bid]
        print(f"3. Removed tag badge {bid} from {parent.get('name', parent.get('id'))}")

# Write
with open(PEN, 'w') as f:
    json.dump(data, f, ensure_ascii=False)
print(f"\nDone: {PEN}")
