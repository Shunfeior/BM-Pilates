import json, random, string

def gen_id():
    return ''.join(random.choice(string.ascii_letters + string.digits) for _ in range(6))

with open('design/BM-Pilates-Design-v1.3.pen', 'r') as f:
    data = json.load(f)

def mk_text(content, fill="$--foreground", fontSize=12, fontWeight="400", lineHeight="1.4", width="fill_container"):
    style = "Semi Bold" if fontWeight in ("600","700") else "Regular"
    return {"type":"text","id":gen_id(),"name":content[:20],"content":content,"fill":fill,"fontSize":fontSize,"fontWeight":fontWeight,"lineHeight":lineHeight,"width":width,"textGrowth":"fixed-width","fontName":{"family":"Inter","style":style}}

def mk_frame(name, width="fill_container", height=None, layout=None, gap=8, padding=12, fill=None, cornerRadius=0, children=None):
    f = {"type":"frame","id":gen_id(),"name":name,"width":width,"layout":layout,"gap":gap,"padding":padding,"cornerRadius":cornerRadius,"theme":{"Mode":"Light"},"children":children or []}
    if height: f["height"] = height
    if fill: f["fill"] = fill
    return f

def sk_block(name, width, height, fill="#e8e5df", cornerRadius=4):
    return mk_frame(name, width=width, height=height, fill=fill, cornerRadius=cornerRadius)

# ====== 1. Microcopy update ======
microcopy_map = {
    "预约体验课": "给身体一个尝试的机会",
    "了解详情": "看看它如何改变你",
    "搜索问题...": "你的身体在问什么？",
    "提交问题": "把问题交给我们",
}

mc_updated = 0
def apply_microcopy(node):
    global mc_updated
    if node.get('type') == 'text' and node.get('content'):
        c = node['content']
        if c in microcopy_map:
            node['content'] = microcopy_map[c]
            mc_updated += 1
    for child in node.get('children', []):
        apply_microcopy(child)

for child in data['children']:
    apply_microcopy(child)
print(f"Microcopy: {mc_updated} updated")

# ====== 2. Skeleton boards ======

def sk_course_card(idx):
    return mk_frame(f"cs-{idx}", width=340, layout="vertical", gap=12, padding=0, children=[
        sk_block("img", 340, 200, "#d9d5cc", 8),
        mk_frame("body", width="fill_container", layout="vertical", gap=8, padding=12, children=[
            sk_block("tag", 80, 20, "#d9d5cc", 4),
            sk_block("title", 280, 24, "#d9d5cc", 4),
            sk_block("info", 180, 16, "#d9d5cc", 4),
            sk_block("price", 120, 20, "#d9d5cc", 4),
        ])
    ])

course_grid = mk_frame("grid", width="fill_container", layout="vertical", gap=24, padding=16, children=[
    mk_frame("row1", width="fill_container", layout="horizontal", gap=24, padding=0,
        children=[sk_course_card(1), sk_course_card(2), sk_course_card(3)]),
    mk_frame("row2", width="fill_container", layout="horizontal", gap=24, padding=0,
        children=[sk_course_card(4), sk_course_card(5), sk_course_card(6)]),
])

course_sk = mk_frame("课程骨架屏", width=1440, layout="vertical", gap=12, padding=24, fill="$--background", children=[
    mk_text("课程网格骨架屏", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("Load state: 3x2 card skeleton. shimmer #9bce76@50%, stagger 100ms, total ~1.6s", fill="$--muted-foreground", fontSize=12),
    mk_text("Animation: cubic-bezier(0.4,0,0.2,1) 1.5s infinite, 90deg, base #d9d5cc > highlight #e8e5df", fill="$--accent", fontSize=11),
    course_grid
])
course_sk["x"] = 9305
course_sk["y"] = 6300

def sk_blog_card(idx):
    return mk_frame(f"bs-{idx}", width=340, layout="vertical", gap=10, padding=0, children=[
        sk_block("img", 340, 192, "#d9d5cc", 8),
        mk_frame("body", width="fill_container", layout="vertical", gap=8, padding=16, children=[
            sk_block("cat", 64, 18, "#d9d5cc", 4),
            sk_block("t1", 300, 20, "#d9d5cc", 4),
            sk_block("t2", 200, 20, "#d9d5cc", 4),
            sk_block("e1", 300, 14, "#d9d5cc", 4),
            sk_block("e2", 260, 14, "#d9d5cc", 4),
            sk_block("date", 100, 14, "#d9d5cc", 4),
        ])
    ])

blog_grid = mk_frame("grid", width="fill_container", layout="vertical", gap=24, padding=16, children=[
    mk_frame("r1", width="fill_container", layout="horizontal", gap=24, padding=0,
        children=[sk_blog_card(i) for i in range(1,4)]),
    mk_frame("r2", width="fill_container", layout="horizontal", gap=24, padding=0,
        children=[sk_blog_card(i) for i in range(4,7)]),
    mk_frame("r3", width="fill_container", layout="horizontal", gap=24, padding=0,
        children=[sk_blog_card(i) for i in range(7,10)]),
])

blog_sk = mk_frame("知识库骨架屏", width=1440, layout="vertical", gap=12, padding=24, fill="$--background", children=[
    mk_text("知识库列表骨架屏", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("Load state: 3x3 BlogCard skeleton. stagger 80ms, total ~1.3s", fill="$--muted-foreground", fontSize=12),
    blog_grid
])
blog_sk["x"] = 10825
blog_sk["y"] = 6300

article_sk = mk_frame("文章详情骨架屏", width=1440, layout="vertical", gap=12, padding=24, fill="$--background", children=[
    mk_text("知识库详情骨架屏", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("Load state: title > meta > divider > paragraphs > image, stagger 50ms/para", fill="$--muted-foreground", fontSize=12),
    mk_frame("article", width=680, layout="vertical", gap=12, padding=24, children=[
        sk_block("cat", 80, 22, "#d9d5cc", 4),
        sk_block("t1", 620, 32, "#d9d5cc", 4),
        sk_block("t2", 450, 32, "#d9d5cc", 4),
        mk_frame("meta", width="fill_container", layout="horizontal", gap=16, padding=0, children=[
            sk_block("a", 120, 16, "#d9d5cc", 4),
            sk_block("d", 100, 16, "#d9d5cc", 4),
        ]),
        sk_block("div", 680, 2, "#e8e5df", 0),
    ] + [sk_block("p%d"%i, 680 if i%2 else 620, 16, "#d9d5cc", 3) for i in range(1,9)] + [
        sk_block("img", 680, 340, "#d9d5cc", 8),
    ] + [sk_block("p%d"%i, 680 if i%2 else 580, 16, "#d9d5cc", 3) for i in range(9,12)])
])
article_sk["x"] = 9305
article_sk["y"] = 6900

qa_sk = mk_frame("Q&A 骨架屏", width=1440, layout="vertical", gap=12, padding=24, fill="$--background", children=[
    mk_text("Q&A列表骨架屏", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("Load state: search > tags > 10 accordion items. stagger: search(0ms) > tags(100ms) > items(60ms)", fill="$--muted-foreground", fontSize=12),
    sk_block("search", 680, 44, "#d9d5cc", 8),
    mk_frame("tags", width="fill_container", layout="horizontal", gap=8, padding=0, children=[
        sk_block("t", 72 if i%3 else 80, 28, "#d9d5cc", 14) for i in range(6)
    ]),
    mk_frame("list", width="fill_container", layout="vertical", gap=4, padding=8, children=[
        mk_frame("qa%d"%i, width="fill_container", layout="vertical", gap=4, padding=4, children=[
            mk_frame("hdr", width="fill_container", layout="horizontal", gap=12, padding=0, children=[
                sk_block("q", 24, 24, "#d9d5cc", 12),
                sk_block("t", 500, 20, "#d9d5cc", 4),
            ]),
            sk_block("div", 680, 1, "#e8e5df", 0),
        ]) for i in range(1,11)
    ]),
])
qa_sk["x"] = 10825
qa_sk["y"] = 6900

shimmer_sk = mk_frame("Shimmer动画规范", width=1440, layout="vertical", gap=12, padding=24, fill="$--background", children=[
    mk_text("Shimmer动画技术规范", fill="$--foreground", fontSize=16, fontWeight="700"),
    mk_text("Global skeleton shimmer reference", fill="$--muted-foreground", fontSize=12),
    mk_frame("spec", width="fill_container", layout="vertical", gap=8, padding=16, fill="$--card", cornerRadius=8, children=[
        mk_text("Skeleton base: #d9d5cc (between bg #F5F3EE and card)", fill="$--foreground", fontSize=12),
        mk_text("Shimmer highlight: #e8e5df (one level lighter than base)", fill="$--foreground", fontSize=12),
        mk_text("Easing: cubic-bezier(0.4,0,0.2,1), duration 1.5s, infinite", fill="$--foreground", fontSize=12),
        mk_text("Gradient: linear-gradient(90deg, base 0%, highlight 40%, highlight 60%, base 100%)", fill="$--foreground", fontSize=12),
        mk_text("Brand shimmer: optional $--primary #9bce76@50% instead of highlight", fill="$--accent", fontSize=12, fontWeight="500"),
        mk_text("Accessibility: aria-busy=true aria-label=loading", fill="$--muted-foreground", fontSize=11),
    ])
])
shimmer_sk["x"] = 9305
shimmer_sk["y"] = 7600

new_boards = [course_sk, blog_sk, article_sk, qa_sk, shimmer_sk]
for b in new_boards:
    data['children'].append(b)

# ====== 3. Save ======
with open('design/BM-Pilates-Design-v1.3.pen', 'w') as f:
    json.dump(data, f, ensure_ascii=False)

total = len(data['children'])
print(f"Skeletons: {len(new_boards)} boards added")
print(f"Top-level nodes: {total}")
print("Done")
