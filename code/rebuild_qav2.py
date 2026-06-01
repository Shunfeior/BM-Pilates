#!/usr/bin/env python3
"""Rebuild Q&A-v2 page from 课程体系-v2 shell, with proper width and layout"""
import json, copy, random, string, sys

PEN = 'BM-Pilates-Design-v1.3.pen'

with open(PEN, 'r', encoding='utf-8') as f:
    doc = json.load(f)

def find_node(node, nid):
    if isinstance(node, dict):
        if node.get('id') == nid: return node
        for c in node.get('children', []):
            r = find_node(c, nid)
            if r: return r
    return None

def gid():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def deep_replace_ids(node):
    if isinstance(node, dict):
        if 'id' in node: node['id'] = gid()
        for child in node.get('children', []): deep_replace_ids(child)

# 1. Deep-copy 课程体系-v2 as shell
v2 = find_node(doc, 'RV5lNK')
if not v2: print("ERROR"); sys.exit(1)

page = copy.deepcopy(v2)
page['name'] = 'Q&A-v2'
page['x'] = 25000; page['y'] = 3000
deep_replace_ids(page)

nav = None; ftr = None
for c in page['children']:
    if c.get('name') == 'Component/Navbar': nav = c
    elif c.get('name') == '页脚': ftr = c
page['children'] = [nav, ftr]
print(f"Shell: Nav={nav['id']}, Ftr={ftr['id']}")

# 2. Tag chips
def tag_chips_row():
    data = [("全部","64",True),("身体问题","27",False),("专业认证","8",False),
            ("训练效果","24",False),("课程选择","18",False),("器械相关","8",False)]
    row = {"type":"frame","id":gid(),"name":"tag-chips","layout":"horizontal","gap":8,"children":[]}
    for label,count,active in data:
        row["children"].append({
            "type":"frame","id":gid(),"name":"tag-"+label,
            "fill":"$--ring" if active else "#F0F4EF","cornerRadius":100,"padding":[6,14],
            "layout":"horizontal","gap":4,"counterAxisAlignItems":"CENTER",
            "children":[
                {"type":"text","id":gid(),"content":label,
                 "fill":"#FFFFFF" if active else "$--accent","fontFamily":"Inter","fontSize":13,
                 "fontWeight":"600" if active else "400"},
                {"type":"text","id":gid(),"content":count,
                 "fill":"#FFFFFF" if active else "$--accent","fontFamily":"Inter","fontSize":12,
                 "fontWeight":"400","opacity":0.7},
        ]})
    return row

# 3. QA collapsed item (Dbeb8 template)
def make_item(question, num):
    tpl = find_node(doc, 'Dbeb8')
    if not tpl: return None
    item = copy.deepcopy(tpl)
    item.pop('layout', None)
    item['name'] = f'qa-item-{num}'
    
    for c in item.get('children', []):
        if c.get('name') == 'qa-header':
            header = c
            header['justifyContent'] = 'space_between'
            header['alignItems'] = 'center'
            for cc in header.get('children', []):
                if cc.get('type') == 'text' and cc.get('name') != 'icon':
                    cc['content'] = question
                elif cc.get('type') == 'icon':
                    cc['icon'] = 'plus'
                elif cc.get('type') == 'text' and cc.get('name') == 'icon':
                    cc['type'] = 'icon'; cc['icon'] = 'plus'; cc['library'] = 'lucide'
                    cc['width'] = 20; cc['height'] = 20; cc['fill'] = '$--foreground'
                    for k in ['content','fontFamily','fontSize','fontWeight']: cc.pop(k, None)
            break
    item['children'] = [header]
    deep_replace_ids(item)
    return item

# 4. Build sections
hero = {
    "type":"frame","id":gid(),"name":"qa-hero","width":"fill_container","layout":"vertical",
    "padding":[80,80,60,80],"gap":16,"primaryAxisAlignItems":"CENTER","counterAxisAlignItems":"CENTER",
    "children":[
        {"type":"text","id":gid(),"name":"qa-label","fill":"$--accent","content":"Q & A",
         "fontFamily":"Inter","fontSize":14,"fontWeight":"600","letterSpacing":4},
        {"type":"text","id":gid(),"name":"qa-title","fill":"$--foreground","content":"普拉提百科",
         "fontFamily":"Noto Serif SC","fontSize":42,"fontWeight":"700"},
        {"type":"text","id":gid(),"name":"qa-subtitle","fill":"$--muted-foreground",
         "content":"关于身体，你想知道的都在这里","fontFamily":"Inter","fontSize":16,"fontWeight":"400"},
]}

search_bar = {
    "type":"frame","id":gid(),"name":"qa-search-bar","width":"fill_container","layout":"vertical",
    "fill":"$--background","padding":[20,80],"gap":16,"stroke":"$--border","strokeWidth":{"bottom":1},
    "children":[
        {"type":"frame","id":gid(),"name":"search-row","width":"fill_container","layout":"horizontal",
         "primaryAxisAlignItems":"SPACE_BETWEEN","counterAxisAlignItems":"CENTER",
         "children":[
            {"type":"frame","id":gid(),"name":"search-box","width":480,"layout":"horizontal",
             "fill":"$--card","stroke":"$--border","strokeWidth":{"all":1},"cornerRadius":8,
             "padding":[10,16],"gap":10,"counterAxisAlignItems":"CENTER",
             "children":[
                {"type":"icon","id":gid(),"width":16,"height":16,"icon":"search","library":"lucide","fill":"$--muted-foreground"},
                {"type":"text","id":gid(),"content":"搜索问题...","fill":"#9CA3AF","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
            ]},
            {"type":"text","id":gid(),"name":"btn-clear","content":"清除筛选","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400"},
        ]},
        {"type":"frame","id":gid(),"name":"tag-row","width":"fill_container","layout":"vertical","gap":10,
         "children":[
            {"type":"text","id":gid(),"content":"可同时选中多个标签，结果取交集","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":12,"fontWeight":"400"},
            tag_chips_row(),
        ]},
]}

questions = [
    "产后多久可以开始练普拉提？","普拉提能改善脊柱侧弯吗？","零基础可以直接上私教课吗？",
    "长期久坐腰痛，普拉提有用吗？","骨盆前倾怎么通过普拉提矫正？","颈椎病能练普拉提吗？",
    "圆肩驼背矫正需要多长时间？","假胯宽能通过普拉提改善吗？","椎间盘突出适合练普拉提吗？",
    "BM的教练有哪些资质认证？","Stott和北极星认证有什么区别？","物理治疗师背景有什么帮助？",
    "练普拉提多久能看到效果？","普拉提和瑜伽有什么区别？","普拉提能减肥吗？",
]
items = [make_item(q, i+1) for i, q in enumerate(questions)]
items = [i for i in items if i]

qa_list = {
    "type":"frame","id":gid(),"name":"qa-list-section","width":"fill_container","layout":"vertical",
    "padding":[40,80,60,80],
    "children":[
        {"type":"frame","id":gid(),"name":"qa-list-inner","width":"fill_container","layout":"vertical",
         "padding":[0,200],
         "children":[
            {"type":"frame","id":gid(),"name":"qa-list-header","width":"fill_container","layout":"horizontal",
             "padding":[0,0,16,0],"primaryAxisAlignItems":"SPACE_BETWEEN","counterAxisAlignItems":"CENTER",
             "children":[
                {"type":"text","id":gid(),"content":"共 64 个问题","fill":"$--foreground","fontFamily":"Noto Serif SC","fontSize":18,"fontWeight":"600"},
                {"type":"text","id":gid(),"name":"btn-expand-all","content":"展开全部","fill":"$--primary","fontFamily":"Inter","fontSize":14,"fontWeight":"500"},
            ]},
            *items,
            {"type":"frame","id":gid(),"name":"pagination","width":"fill_container","layout":"horizontal",
             "padding":[20,0,0,0],"gap":12,"primaryAxisAlignItems":"CENTER","counterAxisAlignItems":"CENTER",
             "children":[
                {"type":"text","id":gid(),"content":"←","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
                {"type":"frame","id":gid(),"fill":"$--ring","cornerRadius":4,"padding":[4,10],
                 "children":[{"type":"text","id":gid(),"content":"1","fill":"#FFFFFF","fontFamily":"Inter","fontSize":14,"fontWeight":"600"}]},
                {"type":"text","id":gid(),"content":"2","fill":"$--foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
                {"type":"text","id":gid(),"content":"3","fill":"$--foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
                {"type":"text","id":gid(),"content":"...","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
                {"type":"text","id":gid(),"content":"5","fill":"$--foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
                {"type":"text","id":gid(),"content":"→","fill":"$--foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"600"},
                {"type":"frame","id":gid(),"fill":"$--card","stroke":"$--border","strokeWidth":{"all":1},"cornerRadius":4,"padding":[4,8],"gap":4,
                 "layout":"horizontal","counterAxisAlignItems":"CENTER",
                 "children":[{"type":"text","id":gid(),"content":"15条/页","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400"}]},
                {"type":"text","id":gid(),"content":"1 / 5 页","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400"},
        ]}]}]}

qa_form = {
    "type":"frame","id":gid(),"name":"qa-form-card","width":"fill_container","layout":"vertical",
    "fill":"$--card","padding":[40,80],"gap":20,
    "children":[
        {"type":"text","id":gid(),"name":"form-title","content":"没找到答案？留下你的问题",
         "fill":"$--foreground","fontFamily":"Noto Serif SC","fontSize":24,"fontWeight":"600"},
        {"type":"text","id":gid(),"name":"form-subtitle","content":"我们的导师会在24小时内为你解答",
         "fill":"$--muted-foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
        {"type":"frame","id":gid(),"name":"form-fields","width":"fill_container","layout":"vertical","gap":16,"padding":[0,200],
         "children":[
            {"type":"frame","id":gid(),"name":"input-nickname","width":"fill_container","fill":"$--background",
             "stroke":"$--border","strokeWidth":{"all":1},"cornerRadius":8,"padding":[12,16],
             "children":[{"type":"text","id":gid(),"content":"昵称（选填）","fill":"#9CA3AF","fontFamily":"Inter","fontSize":14,"fontWeight":"400"}]},
            {"type":"frame","id":gid(),"name":"input-question","width":"fill_container","fill":"$--background",
             "stroke":"$--border","strokeWidth":{"all":1},"cornerRadius":8,"padding":[12,16],"minHeight":120,
             "children":[{"type":"text","id":gid(),"content":"写下你的问题...","fill":"#9CA3AF","fontFamily":"Inter","fontSize":14,"fontWeight":"400"}]},
            {"type":"frame","id":gid(),"name":"btn-submit","fill":"$--primary","cornerRadius":8,"padding":[12,32],
             "primaryAxisAlignItems":"CENTER",
             "children":[{"type":"text","id":gid(),"content":"提交问题","fill":"$--foreground","fontFamily":"Inter","fontSize":15,"fontWeight":"600"}]},
    ]}]}

qa_cta = {
    "type":"frame","id":gid(),"name":"qa-cta","width":"fill_container","layout":"vertical",
    "fill":"$color-bg-dark","padding":[60,80],"gap":16,"primaryAxisAlignItems":"CENTER","counterAxisAlignItems":"CENTER",
    "children":[
        {"type":"text","id":gid(),"name":"cta-title","content":"还有疑问？直接添加顾问聊聊",
         "fill":"#FFFFFF","fontFamily":"Noto Serif SC","fontSize":24,"fontWeight":"600"},
        {"type":"text","id":gid(),"name":"cta-subtitle","content":"添加微信，一对一解答你的所有问题",
         "fill":"#9CA3AF","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
        {"type":"frame","id":gid(),"name":"cta-btn","fill":"$--primary","cornerRadius":8,"padding":[14,36],
         "children":[{"type":"text","id":gid(),"content":"微信咨询","fill":"$--foreground","fontFamily":"Inter","fontSize":16,"fontWeight":"600"}]},
]}

# 5. Insert
for i, s in enumerate([hero, search_bar, qa_list, qa_form, qa_cta]):
    page['children'].insert(i+1, s)

doc['children'].append(page)
print(f"Q&A-v2: {[c.get('name') for c in page['children']]}, items={len(items)}")

# 6. Write to temp, then atomically move (safer against Pencil overwrites)
TMP = PEN + '.tmp'
with open(TMP, 'w', encoding='utf-8') as f:
    json.dump(doc, f, indent=2, ensure_ascii=False)

import os, shutil
shutil.move(TMP, PEN)
print(f"Written: {os.path.getsize(PEN)} bytes")
print(f"Q&A-v2 id={page['id']}")

# Verify
with open(PEN, 'r') as f:
    d2 = json.load(f)
for pg in d2['children']:
    if pg.get('name') == 'Q&A-v2':
        nms = [c.get('name') for c in pg.get('children',[])]
        has_inner = any('qa-list-inner' in str(c) for c in pg.get('children',[]))
        # Check for inner
        for c in pg.get('children',[]):
            if c.get('name') == 'qa-list-section':
                for cc in c.get('children',[]):
                    if cc.get('name') == 'qa-list-inner':
                        print(f"qa-list-inner padding={cc.get('padding')} ✓")
