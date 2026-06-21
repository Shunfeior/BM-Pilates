#!/usr/bin/env python3
"""
Build 知识库-列表 page in BM-Pilates-Design-v1.3.pen.
Phase 2: Knowledge Base List Page.
"""
import json
import random
import string

PEN_FILE = "design/BM-Pilates-Design-v1.3.pen"

def gen_id(length=8):
    """Generate random node ID like existing ones."""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def load():
    with open(PEN_FILE) as f:
        return json.load(f)

def save(doc):
    with open(PEN_FILE, 'w') as f:
        json.dump(doc, f, ensure_ascii=False)

def make_text(name, content, font_family, font_size, font_weight="normal", fill=None, letter_spacing=None):
    """Create a text node."""
    node = {
        "type": "text",
        "id": gen_id(),
        "name": name,
        "content": content,
        "fontFamily": font_family,
        "fontSize": font_size,
        "fontWeight": font_weight,
    }
    if fill:
        node["fill"] = fill
    if letter_spacing:
        node["letterSpacing"] = letter_spacing
    return node

def make_frame(name, children=None, **props):
    """Create a frame node."""
    node = {
        "type": "frame",
        "id": gen_id(),
        "name": name,
    }
    node.update(props)
    if children:
        node["children"] = children
    return node

def make_ref(name, ref_id, width=340, descendants=None, **extra):
    """Create a ref node."""
    node = {
        "type": "ref",
        "ref": ref_id,
        "id": gen_id(),
        "name": name,
        "width": width,
    }
    if descendants:
        node["descendants"] = descendants
    node.update(extra)
    return node

def make_tag_chip(name, label, is_selected=False):
    """Create a tag chip frame with text inside."""
    bg = "$--accent" if is_selected else "#F0F4EF"
    text_color = "#FFFFFF" if is_selected else "$--foreground"
    return make_frame(
        name,
        children=[make_text(
            f"{name}-text",
            label,
            font_family="Inter",
            font_size="$font-size-caption",
            font_weight="600",
            fill=text_color,
        )],
        fill=bg,
        cornerRadius=100,
        gap=4,
        padding=[6, 14],
    )

def make_blog_card_ref(name, category, title, excerpt, date):
    """Create a BlogCard ref with descendants."""
    return make_ref(
        name,
        "0ebdef0a",
        width=340,
        descendants={
            "2aae31be": {"content": category},
            "726eb32a": {"content": title},
            "1e5b1d6c": {"content": excerpt},
            "605c5b1f": {"content": date},
        }
    )

def make_page_num(number, is_active=False):
    """Create a page number button."""
    bg = "$--accent" if is_active else None
    text_color = "#FFFFFF" if is_active else "$--muted-foreground"
    node = make_frame(
        f"page-{number}" + ("-active" if is_active else ""),
        children=[make_text(
            f"page-{number}-text",
            str(number),
            font_family="Inter",
            font_size="$font-size-sm",
            font_weight="600" if is_active else "400",
            fill=text_color,
        )],
        cornerRadius=6,
        padding=[6, 12],
    )
    if bg:
        node["fill"] = bg
    return node

# --- Article data ---
ARTICLES = [
    {
        "category": "训练认知",
        "title": "普拉提入门完全指南：零基础到进阶的每一步",
        "excerpt": "从什么是普拉提到第一节课会发生什么，从器械选择到训练频率，一篇帮你从零了解普拉提的方方面面。",
        "date": "2025年6月4日",
    },
    {
        "category": "孕产健康",
        "title": "产后修复为什么首选普拉提？科学解析",
        "excerpt": "腹直肌分离、盆底肌松弛、骨盆前倾——产后身体变化不是靠节食能解决的。科学解读普拉提为何是最优解。",
        "date": "2025年5月28日",
    },
    {
        "category": "身体康复",
        "title": "脊柱侧弯的普拉提矫正方案：从评估到训练",
        "excerpt": "脊柱侧弯不只是体态问题。BM导师解析评估流程、核心矫正原理及居家训练方案，帮你找回脊柱的平衡。",
        "date": "2025年5月20日",
    },
    {
        "category": "训练认知",
        "title": "颅骶疗法入门：触手可及的身心疗愈",
        "excerpt": "无需复杂的运动基础，通过轻柔的手法触碰，颅骶疗法可以深层放松神经系统，改善睡眠与慢性压力。",
        "date": "2025年5月15日",
    },
    {
        "category": "专业认证",
        "title": "如何选择普拉提教练？BM 给你的 5 个建议",
        "excerpt": "认证只是底线。好的教练能看到你自己看不到的细节。从5个维度帮你找到最适合的普拉提教练。",
        "date": "2025年5月10日",
    },
    {
        "category": "课程选择",
        "title": "体验课 vs 正式课：新手应该怎么选？",
        "excerpt": "第一次来BM最常见的困惑：体验课是不是随便试一下？上完必须买课吗？一文说清三步走路径。",
        "date": "2025年5月5日",
    },
    {
        "category": "器械相关",
        "title": "核心床入门：第一次上器械会经历什么？",
        "excerpt": "核心床不是中世纪刑具。从结构解析到5个入门动作，带你提前了解第一次上器械的全部体验。",
        "date": "2025年4月28日",
    },
    # Placeholder cards for the remaining 2 slots in 3x3 grid
    {
        "category": "身体康复",
        "title": "骨盆前倾：成因、自测与普拉提矫正方案",
        "excerpt": "骨盆前倾是现代久坐族最常见的体态问题之一。了解成因、学会自测，用普拉提重建骨盆中立位。",
        "date": "2025年4月20日",
    },
    {
        "category": "训练认知",
        "title": "普拉提与瑜伽：到底有什么区别？",
        "excerpt": "两者都关注呼吸和身体感知，但底层逻辑截然不同。从呼吸方式到训练目标，一文看懂核心差异。",
        "date": "2025年4月12日",
    },
]


def build_list_page():
    doc = load()
    
    # Build hero section
    hero_label = make_text(
        "kb-label",
        "FROM OUR BLOG",
        font_family="Inter",
        font_size="$font-size-sm",
        font_weight="600",
        fill="$--accent",
        letter_spacing=4,
    )
    hero_title = make_text(
        "kb-title",
        "普拉提知识库",
        font_family="Noto Serif SC",
        font_size="42",
        font_weight="700",
        fill="$--foreground",
    )
    hero_subtitle = make_text(
        "kb-subtitle",
        "专业知识分享，陪你更好地练习与成长",
        font_family="Inter",
        font_size="$font-size-base",
        font_weight="normal",
        fill="$--muted-foreground",
    )
    
    kb_hero = make_frame(
        "kb-hero",
        children=[hero_label, hero_title, hero_subtitle],
        width="fill_container",
        layout="vertical",
        gap=16,
        padding=[80, 80, 60, 80],
    )
    
    # Build tag section
    TAGS = [
        ("全部", True),
        ("身体康复", False),
        ("孕产健康", False),
        ("训练认知", False),
        ("课程选择", False),
        ("专业认证", False),
        ("器械相关", False),
    ]
    tag_chips = make_frame(
        "tag-chips",
        children=[make_tag_chip(f"tag-{t[0]}", t[0], t[1]) for t in TAGS],
        layout="horizontal",
        gap=12,
    )
    
    tag_section = make_frame(
        "kb-tag-section",
        children=[tag_chips],
        width="fill_container",
        padding=[0, 80, 40, 80],
    )
    
    # Build blog grid (3 rows)
    blog_rows = []
    for row_idx in range(3):
        card_indices = range(row_idx * 3, (row_idx + 1) * 3)
        row_cards = []
        for i in card_indices:
            if i < len(ARTICLES):
                a = ARTICLES[i]
                card = make_blog_card_ref(
                    f"blog-card-{i+1:02d}",
                    a["category"],
                    a["title"],
                    a["excerpt"],
                    a["date"],
                )
                row_cards.append(card)
        if row_cards:
            row = make_frame(
                f"blog-row-{row_idx+1}",
                children=row_cards,
                layout="horizontal",
                gap=24,
            )
            blog_rows.append(row)
    
    blog_grid = make_frame(
        "kb-blog-grid",
        children=blog_rows,
        width="fill_container",
        maxWidth=1120,
        layout="vertical",
        gap=24,
        padding=[0, 80, 60, 80],
    )
    
    # Build pagination
    page_arrow_left = make_frame(
        "page-arrow-left",
        children=[make_text(
            "arrow-left-text",
            "⟨",
            font_family="Inter",
            font_size="$font-size-lg",
            font_weight="400",
            fill="$--muted-foreground",
        )],
        cornerRadius=6,
        padding=[4, 8],
    )
    
    page_nav = make_frame(
        "page-nav",
        children=[
            page_arrow_left,
            make_page_num(1, True),
            make_page_num(2, False),
            make_page_num(3, False),
            make_frame(
                "page-ellipsis",
                children=[make_text(
                    "ellipsis-text", "…",
                    font_family="Inter",
                    font_size="$font-size-sm",
                    font_weight="400",
                    fill="$--muted-foreground",
                )],
                cornerRadius=6,
                padding=[6, 8],
            ),
            make_page_num(5, False),
            make_frame(
                "page-arrow-right",
                children=[make_text(
                    "arrow-right-text",
                    "⟩",
                    font_family="Inter",
                    font_size="$font-size-lg",
                    font_weight="400",
                    fill="$--accent",
                )],
                cornerRadius=6,
                padding=[4, 8],
            ),
        ],
        layout="horizontal",
        gap=4,
    )
    
    page_info = make_frame(
        "page-info",
        children=[make_text(
            "page-info-text",
            "1 / 5 页",
            font_family="Inter",
            font_size="$font-size-xs",
            font_weight="400",
            fill="$--muted-foreground",
        )],
    )
    
    pagination = make_frame(
        "kb-pagination",
        children=[page_nav, page_info],
        width="fill_container",
        padding=[28, 12, 0, 12],
        primaryAxisAlignItems="SPACE_BETWEEN",
        counterAxisAlignItems="CENTER",
    )
    
    # Build CTA (copy pattern from Q&A-v2)
    cta_title = make_text(
        "cta-title",
        "准备开始你的普拉提之旅？",
        font_family="Noto Serif SC",
        font_size="$font-size-2xl",
        font_weight="600",
        fill="$--foreground",
    )
    cta_subtitle = make_text(
        "cta-subtitle",
        "预约一节体验课，让身体告诉你答案",
        font_family="Inter",
        font_size="$font-size-sm",
        font_weight="normal",
        fill="#9CA3AF",
    )
    cta_btn_text = make_text(
        "cta-btn-text",
        "微信咨询",
        font_family="Inter",
        font_size="$font-size-base",
        font_weight="600",
        fill="#FFFFFF",
    )
    cta_btn = make_frame(
        "cta-btn",
        children=[cta_btn_text],
        fill="#2D5E3A",
        padding=[14, 36],
    )
    cta_section = make_frame(
        "kb-cta",
        children=[cta_title, cta_subtitle, cta_btn],
        width="fill_container",
        layout="vertical",
        gap=20,
        padding=[48, 280],
        counterAxisAlignItems="CENTER",
        fill="#E9F1E5",
    )
    
    # Build footer (simple ref for now - will be replaced with component later)
    footer_text = make_text(
        "footer-copyright",
        "© 2025 BM Pilates. All rights reserved.",
        font_family="Inter",
        font_size="$font-size-xs",
        font_weight="400",
        fill="$--muted-foreground",
    )
    footer = make_frame(
        "kb-footer",
        children=[footer_text],
        width="fill_container",
        padding=[40, 80],
        counterAxisAlignItems="CENTER",
        fill="$--primary",
    )
    
    # Assemble the page
    navbar = make_ref("Component/Navbar", "Nb90603407", width=1440)
    
    page_children = [
        navbar,
        kb_hero,
        tag_section,
        blog_grid,
        pagination,
        cta_section,
        footer,
    ]
    
    # Position: right of Q&A-v2 pages (ends at ~24700)
    # Last element is at x=22781, w=960 → end at 23741
    # Put at x=24500, y=2500
    page_node = {
        "type": "frame",
        "id": gen_id(6),  # shorter ID like existing pages
        "x": 24500,
        "y": 2500,
        "name": "知识库-列表",
        "theme": {"Mode": "Light"},
        "width": 1440,
        "fill": "$--background",
        "layout": "vertical",
        "counterAxisAlignItems": "CENTER",
        "children": page_children,
    }
    
    doc["children"].append(page_node)
    save(doc)
    print(f"✅ 知识库-列表 page created at x=24500, y=2500")
    print(f"   Page ID: {page_node['id']}")
    print(f"   Children: {len(page_children)} layers")
    print(f"   BlogCards: {sum(1 for a in ARTICLES)} articles")

if __name__ == "__main__":
    build_list_page()
