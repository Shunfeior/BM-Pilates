#!/usr/bin/env python3
"""
Build 知识库-详情 page in BM-Pilates-Design-v1.3.pen.
Phase 3: Knowledge Base Detail Page (Article 1 - 普拉提入门完全指南).
"""
import json
import random
import string

PEN_FILE = "design/BM-Pilates-Design-v1.3.pen"

def gen_id(length=8):
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def load():
    with open(PEN_FILE) as f:
        return json.load(f)

def save(doc):
    with open(PEN_FILE, 'w') as f:
        json.dump(doc, f, ensure_ascii=False)

def make_text(name, content, font_family, font_size, font_weight="normal", fill=None, letter_spacing=None, line_height=None):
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
    if line_height:
        node["lineHeight"] = line_height
    return node

def make_frame(name, children=None, **props):
    node = {"type": "frame", "id": gen_id(), "name": name}
    node.update(props)
    if children:
        node["children"] = children
    return node

def make_ref(name, ref_id, width=340, descendants=None, **extra):
    node = {"type": "ref", "ref": ref_id, "id": gen_id(), "name": name, "width": width}
    if descendants:
        node["descendants"] = descendants
    node.update(extra)
    return node

def make_blog_card_ref(name, category, title, excerpt, date):
    return make_ref(name, "0ebdef0a", width=340, descendants={
        "2aae31be": {"content": category},
        "726eb32a": {"content": title},
        "1e5b1d6c": {"content": excerpt},
        "605c5b1f": {"content": date},
    })

def make_tag_chip(name, label, is_selected=True):
    bg = "$--accent" if is_selected else "#F0F4EF"
    text_color = "#FFFFFF" if is_selected else "$--foreground"
    return make_frame(
        name,
        children=[make_text(f"{name}-text", label, "Inter", "$font-size-caption", "600", text_color)],
        fill=bg, cornerRadius=100, gap=4, padding=[6, 14],
    )


def build_detail_page():
    doc = load()
    
    # ====== 1. Navbar ======
    navbar = make_ref("Component/Navbar", "Nb90603407", width=1440)
    
    # ====== 2. Article Header ======
    # Breadcrumb
    breadcrumb_sep = make_text("bc-sep1", ">", "Inter", "$font-size-sm", "400", "$--muted-foreground")
    breadcrumb_sep2 = make_text("bc-sep2", ">", "Inter", "$font-size-sm", "400", "$--muted-foreground")
    
    breadcrumb = make_frame(
        "breadcrumb",
        children=[
            make_text("bc-home", "首页", "Inter", "$font-size-sm", "400", "$--accent"),
            breadcrumb_sep,
            make_text("bc-kb", "知识库", "Inter", "$font-size-sm", "400", "$--accent"),
            breadcrumb_sep2,
            make_text("bc-current", "普拉提入门完全指南", "Inter", "$font-size-sm", "400", "$--foreground"),
        ],
        layout="horizontal",
        gap=8,
        counterAxisAlignItems="CENTER",
    )
    
    # Category tag
    category_tag = make_tag_chip("article-category-tag", "训练认知", True)
    
    # Title
    article_title = make_text(
        "article-title",
        "普拉提入门完全指南：零基础到进阶的每一步",
        "Noto Serif SC", "42", "700", "$--foreground"
    )
    
    # Meta row
    meta_dot1 = make_text("meta-dot1", "·", "Inter", "$font-size-sm", "400", "$--muted-foreground")
    meta_dot2 = make_text("meta-dot2", "·", "Inter", "$font-size-sm", "400", "$--muted-foreground")
    
    meta_row = make_frame(
        "article-meta",
        children=[
            make_text("meta-date", "📅 2025年6月4日", "Inter", "$font-size-sm", "400", "$--muted-foreground"),
            meta_dot1,
            make_text("meta-readtime", "⏱ 阅读约 10 分钟", "Inter", "$font-size-sm", "400", "$--muted-foreground"),
            meta_dot2,
            make_text("meta-author", "✍ BM导师团队", "Inter", "$font-size-sm", "400", "$--muted-foreground"),
        ],
        layout="horizontal",
        gap=8,
        counterAxisAlignItems="CENTER",
    )
    
    # Hero image placeholder
    hero_image_placeholder = make_frame(
        "hero-image",
        children=[make_text("hero-img-placeholder", "🖼 头图区域", "Inter", "$font-size-base", "400", "$--muted-foreground")],
        width=720,
        height=440,
        fill="$--secondary",
        cornerRadius=16,
        primaryAxisAlignItems="CENTER",
        counterAxisAlignItems="CENTER",
    )
    
    # Assemble header
    article_header = make_frame(
        "article-header",
        children=[breadcrumb, category_tag, article_title, meta_row, hero_image_placeholder],
        width=720,
        layout="vertical",
        gap=20,
        padding=[80, 0, 32, 0],
    )
    
    # ====== 3. Article Body ======
    # We'll build the rich content sections inline
    
    def make_h2(text):
        return make_text("h2", text, "Noto Serif SC", "28", "700", "$--foreground")
    
    def make_h3(text):
        return make_text("h3", text, "Noto Serif SC", "22", "600", "$--foreground")
    
    def make_para(text):
        return make_text("p", text, "Inter", "17", "400", "$--foreground", line_height="1.8")
    
    def make_blockquote(text):
        """Blockquote with left accent bar (Pencil doesn't support per-side strokes)."""
        quote_text = make_text("bq-text", text, "Inter", "16", "400", "$--foreground", line_height="1.8")
        left_bar = make_frame("bq-bar", children=[], width=4, height="fill_container", fill="$--accent")
        content = make_frame(
            "bq-content",
            children=[quote_text],
            width="fill_container",
            fill="$--secondary",
            padding=[16, 20],
            layout="vertical",
        )
        return make_frame(
            "blockquote",
            children=[left_bar, content],
            width="fill_container",
            cornerRadius=8,
            clip=True,
            layout="horizontal",
        )
    
    def make_ul(items):
        lis = []
        for item in items:
            dot = make_text("li-dot", "•", "Inter", "17", "400", "$--accent")
            text = make_text("li-text", item, "Inter", "17", "400", "$--foreground", line_height="1.8")
            row = make_frame("li", children=[dot, text], layout="horizontal", gap=8, counterAxisAlignItems="BASELINE")
            lis.append(row)
        return make_frame("ul", children=lis, width="fill_container", layout="vertical", gap=10, padding=[0, 0, 0, 0])
    
    def make_body_section(name, elements, top_pad=0, bottom_pad=0):
        """Wrap a series of body elements (h2, h3, p, ul, blockquote) in a section frame."""
        section_children = []
        for elem in elements:
            if isinstance(elem, tuple):
                # (spacer_height) tuple
                spacer = make_frame("spacer", children=[], width="fill_container", height=elem[0])
                section_children.append(spacer)
            else:
                section_children.append(elem)
                
        padding = []
        if top_pad > 0 or bottom_pad > 0:
            padding = [top_pad, 0, bottom_pad, 0]
        
        return make_frame(
            name,
            children=section_children,
            width=720,
            layout="vertical",
            gap=16,
            padding=padding if padding else None,
        )
    
    # ---- Article content sections ----
    
    # Section: What is Pilates
    sec1 = make_body_section("sec-1", [
        make_h2("什么是普拉提？——不是瑜伽，不是健身，是身体控制"),
        make_para("普拉提（Pilates）由德国人约瑟夫·普拉提（Joseph Pilates）在20世纪初创立，最初被称为「控制学」（Contrology）。它的核心理念是：通过精准的肌肉控制，让身体在正确的排列中运动。"),
        make_para("与瑜伽追求柔韧性和身心合一不同，普拉提更强调核心力量、脊柱健康和身体控制。它不是高强度的燃脂运动，也不是增肌的力量训练——它是一种重新学习「如何正确使用身体」的方法。"),
        make_h3("普拉提的 6 大核心原则"),
        make_ul([
            "专注（Concentration）——每一个动作都需要全神贯注",
            "控制（Control）——不是力量大小，而是控制力",
            "核心（Centering）——所有动作从核心出发",
            "精准（Precision）——动作质量远大于数量",
            "流畅（Flow）——动作之间的衔接如流水般自然",
            "呼吸（Breath）——用呼吸引导动作",
        ]),
    ])
    
    # Section: Who is it for
    sec2 = make_body_section("sec-2", [
        make_h2("普拉提适合我吗？——8 类人群的自查清单"),
        make_para("普拉提是一项「门槛极低、天花板极高」的运动。无论你是运动员还是办公室白领，无论你是孕妇还是康复患者，都能找到适合自己的训练方式。"),
        # Table as a block
        make_para("适合人群一览："),
        make_blockquote(
            "久坐办公族 → 改善圆肩驼背、缓解腰痛 → 私教课，每周 2 次\n"
            "产后妈妈 → 修复腹直肌分离、盆底肌 → 孕产专项私教\n"
            "体态不良者 → 矫正骨盆前倾、脊柱侧弯 → 体态评估 + 定制方案\n"
            "运动康复需求者 → 术后恢复、慢性疼痛管理 → 物理治疗师指导\n"
            "运动爱好者 → 提升核心力量，预防损伤 → 私教 + 自主训练\n"
            "初学者 → 零基础，想开始运动 → 体验课 → 私教起步\n"
            "中老年人 → 保持关节灵活、防跌倒 → 温和器械训练\n"
            "高压人群 → 改善睡眠、缓解焦虑 → 呼吸训练 + 颅骶疗法"
        ),
    ])
    
    # Section: Reformer vs Mat
    sec3 = make_body_section("sec-3", [
        make_h2("器械还是垫上？——初学者如何选择"),
        make_para("这是每个初学者都会问的问题。"),
        make_blockquote("从核心床（Reformer）开始。核心床的弹簧系统提供可调节的阻力，既能辅助你完成动作（降低难度），也能增加挑战（提升强度）。对于零基础的初学者来说，器械的反馈感远强于垫上——你能准确感受到「哪里在发力」。"),
        make_h3("5 大器械简介"),
        make_ul([
            "核心床（Reformer）——最常用，滑床 + 弹簧系统，适合所有级别",
            "凯迪拉克床（Cadillac）——悬吊训练，适合脊柱牵引和康复",
            "稳踏椅（Wunda Chair）——下肢强化，小而强大的训练工具",
            "梯桶（Ladder Barrel）——脊柱柔韧性训练",
            "脊柱矫正器（Spine Corrector）——针对性体态矫正",
        ]),
    ])
    
    # Section: First class
    sec4 = make_body_section("sec-4", [
        make_h2("第一节课会发生什么？——完整流程揭秘"),
        make_para("很多人对第一节课充满未知和紧张。以下是 BM 私教体验课的完整流程："),
        make_h3("阶段 1：课前沟通（5 分钟）"),
        make_para("教练会了解你的运动背景、身体状况、训练目标和任何伤病史。"),
        make_h3("阶段 2：体态评估（10 分钟）"),
        make_para("这是普拉提私教课的核心环节。教练会从正面、侧面、背面观察你的头部位置、肩部水平、脊柱曲度、骨盆位置、膝盖和足踝排列。"),
        make_h3("阶段 3：核心床体验（25 分钟）"),
        make_para("从呼吸练习开始 → 基础动作序列 → 观察发力模式 → 实时纠正。"),
        make_h3("阶段 4：课后反馈（5 分钟）"),
        make_para("教练总结你的身体状况，给出训练建议和频率规划。"),
        make_blockquote("💡 课前准备：穿贴身运动服（方便教练观察体态），不要过饱，带一颗开放的心。"),
    ])
    
    # Section: Frequency
    sec5 = make_body_section("sec-5", [
        make_h2("训练频率与效果时间线"),
        make_para("关键不在单次训练的强度，而在持续性。建议每周 2-3 次，配合每天 10 分钟课后练习。"),
        make_para(
            "1-2 周：开始感知深层核心肌群，呼吸模式改善\n"
            "4-6 周：体态开始变化——站姿更挺拔，腰痛减轻\n"
            "8-12 周：核心力量明显增强，身体线条改善\n"
            "6 个月：体态问题显著矫正，身体控制力内化为日常习惯"
        ),
    ])
    
    # Section: Myths
    sec6 = make_body_section("sec-6", [
        make_h2("常见误区辟谣"),
        make_h3("误区 1：「普拉提是女性的运动」"),
        make_para("普拉提的创始人就是男性。越来越多的职业运动员（NBA 球员、足球运动员）将普拉提纳入训练体系。核心力量和身体控制不分性别。"),
        make_h3("误区 2：「普拉提太简单了，不出汗」"),
        make_para("普拉提追求的从来不是「出汗」。一个看似简单的核心床动作，需要调动深层核心、控制呼吸、保持精准排列——这比跑步 30 分钟更需要专注力。"),
        make_h3("误区 3：「练普拉提能快速减肥」"),
        make_para("不是最佳减肥工具。但普拉提能重塑身体线条、改善体态、提升代谢。很多学员「体重没变，但看起来瘦了一圈」。"),
        make_h3("误区 4：「看视频就能练」"),
        make_para("普拉提的精髓在精准控制，而精准需要教练的外部眼睛。错误的发力模式不仅无效，还可能加重体态问题。建议至少前 10 节课在教练指导下完成。"),
    ])
    
    # Inline CTA
    inline_cta = make_frame(
        "inline-cta",
        children=[
            make_text("inline-cta-text", "如果你已经读到这里，说明你对自己的身体足够在意。下一步很简单：", "Inter", "16", "400", "$--foreground"),
            make_text("inline-cta-bold", "预约一节体验课，让身体自己告诉你答案。", "Noto Serif SC", "20", "700", "$--foreground"),
        ],
        width=720,
        layout="vertical",
        gap=16,
        padding=[32, 40],
        counterAxisAlignItems="CENTER",
        fill="$--secondary",
        cornerRadius=12,
    )
    
    # Assemble body
    article_body = make_frame(
        "article-body",
        children=[sec1, sec2, sec3, sec4, sec5, sec6, inline_cta],
        width=720,
        layout="vertical",
        gap=48,
        padding=[0, 0, 48, 0],
    )
    
    # ====== 4. Article Footer ======
    back_link = make_text("back-link", "← 返回知识库", "Inter", "$font-size-sm", "500", "$--accent")
    
    tag_row = make_frame(
        "footer-tags",
        children=[make_tag_chip("ft-tag", "训练认知", True)],
        layout="horizontal",
        gap=8,
    )
    
    share_label = make_text("share-label", "分享", "Inter", "$font-size-sm", "400", "$--muted-foreground")
    
    article_footer = make_frame(
        "article-footer",
        children=[back_link, tag_row, share_label],
        width=720,
        layout="vertical",
        gap=16,
        padding=[32, 0, 40, 0],
    )
    
    # Divider between body and footer
    divider = make_frame(
        "divider",
        children=[],
        width=720,
        height=1,
        fill="$--border",
    )
    
    # ====== 5. Related Articles ======
    related_title = make_text(
        "related-title", "相关文章",
        "Noto Serif SC", "$font-size-lg", "700", "$--foreground"
    )
    
    related_cards = [
        make_blog_card_ref("related-1", 
            "孕产健康", "产后修复为什么首选普拉提？科学解析",
            "腹直肌分离、盆底肌松弛、骨盆前倾——产后身体变化不是靠节食能解决的。科学解读普拉提为何是最优解。",
            "2025年5月28日"),
        make_blog_card_ref("related-2",
            "身体康复", "脊柱侧弯的普拉提矫正方案：从评估到训练",
            "脊柱侧弯不只是体态问题。BM导师解析评估流程、核心矫正原理及居家训练方案。",
            "2025年5月20日"),
        make_blog_card_ref("related-3",
            "器械相关", "核心床入门：第一次上器械会经历什么？",
            "核心床不是中世纪刑具。从结构解析到5个入门动作，带你提前了解第一次上器械的全部体验。",
            "2025年4月28日"),
    ]
    
    related_row = make_frame(
        "related-row",
        children=related_cards,
        layout="horizontal",
        gap=24,
    )
    
    related_section = make_frame(
        "related-articles",
        children=[related_title, related_row],
        width=1120,
        layout="vertical",
        gap=24,
        padding=[0, 0, 60, 0],
    )
    
    # ====== 6. CTA ======
    cta_title = make_text("cta-title", "准备开始你的普拉提之旅？", "Noto Serif SC", "$font-size-2xl", "600", "$--foreground")
    cta_subtitle = make_text("cta-subtitle", "预约一节体验课，让身体告诉你答案", "Inter", "$font-size-sm", "normal", "#9CA3AF")
    cta_btn_text = make_text("cta-btn-text", "微信咨询", "Inter", "$font-size-base", "600", "#FFFFFF")
    cta_btn = make_frame("cta-btn", children=[cta_btn_text], fill="#2D5E3A", padding=[14, 36])
    cta_section = make_frame(
        "detail-cta",
        children=[cta_title, cta_subtitle, cta_btn],
        width="fill_container",
        layout="vertical",
        gap=20,
        padding=[48, 280],
        counterAxisAlignItems="CENTER",
        fill="#E9F1E5",
    )
    
    # ====== 7. Footer ======
    footer_text = make_text("footer-copyright", "© 2025 BM Pilates. All rights reserved.", "Inter", "$font-size-xs", "400", "$--muted-foreground")
    footer = make_frame(
        "detail-footer",
        children=[footer_text],
        width="fill_container",
        padding=[40, 80],
        counterAxisAlignItems="CENTER",
        fill="$--primary",
    )
    
    # ====== Assemble Page ======
    page_children = [
        navbar,
        article_header,
        article_body,
        divider,
        article_footer,
        related_section,
        cta_section,
        footer,
    ]
    
    # Position: after 知识库-列表 at x=24500+1440+160=26100
    page_node = {
        "type": "frame",
        "id": gen_id(6),
        "x": 26100,
        "y": 2500,
        "name": "知识库-详情",
        "theme": {"Mode": "Light"},
        "width": 1440,
        "fill": "$--background",
        "layout": "vertical",
        "counterAxisAlignItems": "CENTER",
        "children": page_children,
    }
    
    doc["children"].append(page_node)
    save(doc)
    
    print(f"✅ 知识库-详情 page created at x=26100, y=2500")
    print(f"   Page ID: {page_node['id']}")
    print(f"   Children: {len(page_children)} layers")

if __name__ == "__main__":
    build_detail_page()
