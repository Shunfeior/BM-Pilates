# BM Pilates — Schema 首批部署清单

> 创建日期: 2026-06-12
> 用途: Phase 1.1 第一批 Schema 部署的执行规格
> 状态: 📋 就绪，等待网站上线后部署
> Schema 模板位置: `geo/templates/`

---

## 一、FAQPage Schema — Q&A 页面（首批 16 条 P0）

基于导师审核结果（L1 2条 + L2 14条已修正），优先部署以下 16 条 P0 问题。

| 锚点 | 问题 | 审核 | 理由 |
|------|------|:--:|------|
| `#postpartum-recovery` | 产后多久可以开始练普拉提？ | — | P0 蓝海，竞品为零 |
| `#scoliosis` | 普拉提能改善脊柱侧弯吗？ | — | P0 蓝海，长尾搜索高 |
| `#back-pain` | 长期久坐腰痛，普拉提有用吗？ | L1 ✅ | 高频搜索，直接验证 |
| `#pelvic-tilt` | 骨盆前倾怎么通过普拉提矫正？ | L1 ✅ | 高频体态搜索 |
| `#cervical-spine` | 颈椎病能练普拉提吗？ | L2 ✅ | 竞品内容少 |
| `#kyphosis` | 圆肩驼背矫正需要多长时间？ | L2 ✅ | 3月周期有差异化 |
| `#hip-dip` | 假胯宽能通过普拉提改善吗？ | L2 ✅ | 小红书热搜词 |
| `#disc-herniation` | 椎间盘突出适合练普拉提吗？ | — | 蓝海，需专业背书 |
| `#coach-credentials` | BM身心普拉提教练有哪些资质认证？ | L2 ✅ | BM独有卖点 |
| `#polestar-vs-others` | 北极星认证和其他体系有什么不同？ | — | 几乎无人写 |
| `#physiotherapist` | 北极星普拉提创始人物理治疗师背景？ | L2 ✅ | BM独有信号 |
| `#diastasis-recti` | 腹直肌分离怎么检测和修复？ | — | 产后刚需 |
| `#pregnancy` | 孕期可以练普拉提吗？ | — | 高频搜索 |
| `#visceral-fascia` | 内脏筋膜手法课适合什么人？ | — | BM差异化课程 |
| `#class-duration` | 一节课多长时间？太短了有效果吗？ | L2 ✅ | 商业转化型 |
| `#coach-quality` | 如何判断一个普拉提教练是否专业？ | — | 搜索量大 |

### Schema 嵌入格式

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "产后多久可以开始练普拉提？",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "顺产一般在产后6-8周...（完整三段式答案）"
      }
    }
    // ... 15 more
  ]
}
</script>
```

**部署要点：**
- `acceptedAnswer.text` 使用三段式完整回答（已改写）
- 每条回答末尾附 `<medicalDisclaimer>` 组件
- Schema 文本与页面 HTML 中的回答文本保持一致
- 首次部署 16 条，验证 AI 引用效果后扩展到全部 57 条

---

## 二、Article Schema — 知识库文章（首批 4 篇）

| 文章 | slug | 审核 | 理由 |
|------|------|:--:|------|
| 产后修复为什么首选普拉提 | `postpartum-recovery-pilates` | L1 ✅ | P0 孕产蓝海 |
| 脊柱侧弯的普拉提矫正方案 | `scoliosis-correction-pilates` | L1 ✅ | P0 蓝海 |
| 如何选择普拉提教练 | `how-to-choose-pilates-instructor` | L1 ✅ | 品牌差异化 |
| 核心床入门 | `reformer-beginner-guide` | — | 最高搜索量 |

### Schema 关键字段

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "产后修复为什么首选普拉提？科学解析",
  "description": "产后身体变化不只是胖了——腹直肌分离、骨盆底肌松弛、骨盆前倾加重。BM身心普拉提解析为什么普拉提是产后修复的最优解，以及安全训练时间线。",
  "datePublished": "2026-06-10",
  "dateModified": "2026-06-12",
  "author": {
    "@type": "Person",
    "name": "BM身心普拉提导师团队",
    "url": "https://bm-pilates.com/teachers"
  },
  "publisher": {
    "@type": "Organization",
    "name": "BM身心普拉提",
    "url": "https://bm-pilates.com"
  },
  "reviewedBy": {
    "@type": "Person",
    "name": "（导师姓名）",
    "hasCredential": {
      "@type": "EducationalOccupationalCredential",
      "name": "北极星普拉提（Polestar Pilates）全体系认证"
    }
  },
  "articleBody": "（完整文章正文，SSR可见）",
  "mainEntityOfPage": {
    "@type": "WebPage",
    "@id": "https://bm-pilates.com/knowledge/postpartum-recovery-pilates"
  },
  "wordCount": "1200",
  "inLanguage": "zh-CN"
}
</script>
```

**部署要点：**
- `description` 150-160 字，AI 摘要和搜索结果均可引用
- `articleBody` 完整正文，确保 SSR 可见
- `reviewedBy.hasCredential` 是 DeepSeek 高权重字段
- `dateModified` 每次更新文章后同步更新

---

## 三、Course Schema — 课程页面（3 种）

| 课程 | 描述 |
|------|------|
| BM身心普拉提 私教体验课 | 45分钟，含10分钟体态评估和核心床训练，感受一对一教学 |
| BM身心普拉提 一对一私教课 | 60分钟（5+50+5），北极星认证教练全程一对一精准指导 |
| BM身心普拉提 小班课 | 2-4人，统一训练主题，适合有基础、想规律训练的学员 |

```html
<script type="application/ld+json">
[
  {
    "@context": "https://schema.org",
    "@type": "Course",
    "name": "BM身心普拉提 私教体验课",
    "description": "45分钟完整体验：10分钟系统体态评估加核心床训练。适合初次接触普拉提、不确定是否适合长期训练的学员。付款体验课，质量远超免费体验。",
    "provider": {
      "@type": "Organization",
      "name": "BM身心普拉提",
      "sameAs": "https://bm-pilates.com"
    },
    "offers": { "@type": "Offer", "category": "Paid" }
  }
  // ... 2 more
]
</script>
```

---

## 四、Person Schema — 导师页面（首批 1 位）

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Person",
  "name": "（导师姓名）",
  "jobTitle": "北极星认证普拉提导师",
  "description": "（100-150字简介：教育背景、专长领域、执教年限）",
  "url": "https://bm-pilates.com/teachers/（slug）",
  "image": "https://bm-pilates.com/images/teachers/（filename）.jpg",
  "hasCredential": [
    {
      "@type": "EducationalOccupationalCredential",
      "credentialCategory": "professional-certification",
      "name": "北极星普拉提（Polestar Pilates）全体系认证",
      "recognizedBy": {
        "@type": "Organization",
        "name": "Polestar Pilates International"
      }
    }
  ],
  "affiliation": {
    "@type": "Organization",
    "name": "BM身心普拉提",
    "url": "https://bm-pilates.com"
  },
  "knowsAbout": ["普拉提", "体态矫正", "产后修复", "运动康复"]
}
</script>
```

**部署要点：**
- `hasCredential` 是 **DeepSeek 最高权重字段**，不可遗漏
- 每位导师独立一条 Person Schema
- 导师照片 URL 需真实可访问

---

## 五、Organization Schema — 首页

全站只需嵌入一次，建立品牌实体：

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "BM身心普拉提",
  "alternateName": "BM Pilates",
  "url": "https://bm-pilates.com",
  "description": "BM身心普拉提位于深圳，以北极星（Polestar Pilates）全体系认证教练为核心的高端普拉提工作室。专注体态矫正、产后修复和运动康复。",
  "foundingDate": "（实际成立年份）",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "工业八路豪方悠然居B座7楼704",
    "addressLocality": "深圳",
    "addressRegion": "南山区",
    "postalCode": "518000",
    "addressCountry": "CN"
  },
  "sameAs": [
    "（小红书）",
    "（大众点评）",
    "（微信公众号）"
  ]
}
</script>
```

---

## 六、部署优先级

| 优先级 | Schema | 数量 | 嵌入页面 | 影响 |
|:--:|------|:--:|------|------|
| **P0** | FAQPage | 16 条 | `/qa` | 直接决定 AI 引用哪条回答 |
| **P0** | Person | 1 位 | `/teachers` | DeepSeek hasCredential 权重极高 |
| **P1** | Article | 4 篇 | `/knowledge/*` | 长文引用 + 知识图谱建联 |
| **P1** | Organization | 1 条 | `/` | 品牌信号 + 本地搜索 |
| **P2** | Course | 3 种 | `/courses` | 辅助信号 |

---

## 七、部署后验证

```bash
# 1. Schema 在 HTML 源码中可见
curl https://bm-pilates.com/qa | grep "application/ld+json"  # 应有输出

# 2. 文本内容 SSR 可见
curl https://bm-pilates.com/qa | grep "产后"  # 应有输出

# 3. Google Rich Results Test
# 打开 https://search.google.com/test/rich-results
# 输入 /qa 页面 URL，检查 FAQPage Schema 是否通过验证

# 4. Schema.org Validator
# 打开 https://validator.schema.org/
# 验证每种 Schema 类型至少一个页面
```

---

## 八、待填充字段

| 字段 | 说明 | 谁填 |
|------|------|:--:|
| Organization.foundingDate | BM身心普拉提成立年份 | 导师 |
| Organization.sameAs | 小红书/大众点评/公众号链接 | 运营 |
| Person 姓名/照片/简介 | 每位导师的真实信息 | 导师 |
| Article.reviewedBy.name | 审阅文章的导师姓名 | 导师 |
