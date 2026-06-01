#!/usr/bin/env python3
"""Add empty state, sticky annotation, and pagination annotation to Q&A-v2"""
import json, copy, random, string

PEN = 'BM-Pilates-Design-v1.3.pen'

with open(PEN, 'r', encoding='utf-8') as f:
    doc = json.load(f)

def gid():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

def deep_replace_ids(node):
    if isinstance(node, dict):
        if 'id' in node: node['id'] = gid()
        for child in node.get('children', []): deep_replace_ids(child)

# Find Q&A-v2
qa_v2 = None
for pg in doc['children']:
    if pg.get('name') == 'Q&A-v2':
        qa_v2 = pg; break

if not qa_v2:
    print("ERROR: Q&A-v2 not found"); exit(1)

print(f"Found Q&A-v2: id={qa_v2['id']}")

# ---- EMPTY STATE ----
empty = copy.deepcopy(qa_v2)
empty['name'] = 'Q&A-v2-空状态'
empty['x'] = 26500; empty['y'] = 3000
deep_replace_ids(empty)

for i, c in enumerate(empty['children']):
    if c.get('name') == 'qa-list-section':
        empty['children'][i] = {
            "type":"frame","id":gid(),"name":"qa-empty",
            "width":"fill_container","layout":"vertical",
            "padding":[60,80],"gap":16,"primaryAxisAlignItems":"CENTER","counterAxisAlignItems":"CENTER",
            "children":[
                {"type":"icon","id":gid(),"width":48,"height":48,"icon":"search","library":"lucide","fill":"$--muted-foreground","opacity":0.3},
                {"type":"text","id":gid(),"content":"没有匹配的问题","fill":"$--foreground","fontFamily":"Noto Serif SC","fontSize":20,"fontWeight":"600"},
                {"type":"text","id":gid(),"content":"试试其他标签组合，或直接提交你的问题","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"},
                {"type":"frame","id":gid(),"layout":"horizontal","gap":12,
                 "children":[
                    {"type":"frame","id":gid(),"fill":"$--primary","cornerRadius":8,"padding":[10,24],
                     "children":[{"type":"text","id":gid(),"content":"清除筛选","fill":"$--foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"500"}]},
                    {"type":"frame","id":gid(),"fill":"transparent","stroke":"$--border","strokeWidth":{"all":1},"cornerRadius":8,"padding":[10,24],
                     "children":[{"type":"text","id":gid(),"content":"提交问题","fill":"$--muted-foreground","fontFamily":"Inter","fontSize":14,"fontWeight":"400"}]},
        ]}]}
        break

doc['children'].append(empty)
print("Empty state added")

# ---- STICKY ANNOTATION ----
sticky = {
    "type":"frame","id":gid(),"name":"Q&A-v2-Sticky注释",
    "x":26500,"y":6000,"width":1440,"fill":"$--background",
    "layout":"vertical","padding":[40,80],"gap":12,
    "children":[
        {"type":"text","id":gid(),"content":"Sticky 交互注释","fill":"$--foreground","fontFamily":"Noto Serif SC","fontSize":24,"fontWeight":"600"},
        {"type":"frame","id":gid(),"layout":"vertical","gap":8,
         "children":[
            {"type":"text","id":gid(),"content":"1. 搜索栏+标签栏为整体sticky容器，页面加载时位于Hero下方自然位置","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"2. 滚动超过Hero区域后吸附在Navbar下方，z-index低于Navbar高于列表","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"3. 搜索框480px，输入即时过滤，无需按回车","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"4. Tag多选取交集，计数实时反映搜索+Tag交集结果","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"5. 空状态显示'没有匹配的问题'","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
]}]}
doc['children'].append(sticky)

# ---- PAGINATION ANNOTATION ----
pag = {
    "type":"frame","id":gid(),"name":"Q&A-v2-分页注释",
    "x":28000,"y":6000,"width":1440,"fill":"$--background",
    "layout":"vertical","padding":[40,80],"gap":12,
    "children":[
        {"type":"text","id":gid(),"content":"分页规则注释","fill":"$--foreground","fontFamily":"Noto Serif SC","fontSize":24,"fontWeight":"600"},
        {"type":"frame","id":gid(),"layout":"vertical","gap":8,
         "children":[
            {"type":"text","id":gid(),"content":"默认15条/页，可选下拉：10/15/20/30条/页","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"全部64条、15/页=共5页，筛选后27条=2页","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"筛选后<=15条不显示分页","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"分页样式: < 1 2 3 ... 5 > 每页 [15 v] 条 第 [1] / 5 页","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"切换页滚动到列表顶部，展开全部仅当前页","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
            {"type":"text","id":gid(),"content":"极限：选10条/页+64条全部=7页（最大）","fill":"$--foreground","fontFamily":"Inter","fontSize":13,"fontWeight":"400","textGrowth":"fixed-width","width":"fill_container"},
]}]}
doc['children'].append(pag)

# Write atomically
TMP = PEN + '.tmp'
with open(TMP, 'w', encoding='utf-8') as f:
    json.dump(doc, f, indent=2, ensure_ascii=False)
import os; os.replace(TMP, PEN)
print(f"Done: {len(doc['children'])} canvases total")
