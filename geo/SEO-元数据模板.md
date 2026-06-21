# BM Pilates — 全站 SEO Meta 模板

> 创建日期: 2026-06-10
> 用途: 为每种页面类型提供标准化的 `<title>`、`<meta description>`、OG 标签模板
> 部署: 网站上线时每个页面类型各取所需

---

## 一、全局 Meta（全站共享）

```html
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#F5F3EE">
<link rel="canonical" href="<!-- 当前页面规范 URL -->">
<link rel="alternate" hreflang="zh-CN" href="<!-- 当前页面规范 URL -->">

<!-- Open Graph（微信/小红书/社交媒体分享） -->
<meta property="og:site_name" content="BM Pilates">
<meta property="og:locale" content="zh_CN">
<meta property="og:type" content="<!-- 页面类型 -->">
<meta property="og:image" content="https://bm-pilates.com/images/og-default.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:site" content="@BMPilates">
```

---

## 二、首页

```html
<title>BM Pilates | 深圳北极星认证普拉提 · 高端私教工作室</title>
<meta name="description" content="BM Pilates 位于深圳，以北极星（Polestar Pilates）全体系认证教练为核心。专注体态矫正、产后修复和运动康复，提供一对一私教和精品小班课程。预约专属体验。">
<meta property="og:title" content="BM Pilates — 深圳高端普拉提工作室">
<meta property="og:description" content="北极星认证教练团队 · 全曼丽丘进口器械 · 一对一私密训练空间">
<meta property="og:type" content="website">
```

**说明：** title 含核心关键词「北极星认证」「深圳」「高端私教」，description 150 字摘要。

---

## 三、课程页

```html
<title>课程体系 — BM Pilates | 私教体验课 · 一对一私教 · 精品小班</title>
<meta name="description" content="BM Pilates 提供三种课程形式：私教体验课（含体态评估+核心床训练）、一对一私教课（55分钟定制化训练）、精品小班课（2-4人）。由北极星认证教练一对一手把手指导。">
<meta property="og:title" content="BM Pilates 课程体系">
<meta property="og:description" content="体验课 · 私教课 · 小班课 — 找到适合您的训练方式">
<meta property="og:type" content="website">
```

---

## 四、Q&A 列表页

```html
<title>普拉提百科 — BM Pilates | 常见问题与专业解答</title>
<meta name="description" content="BM Pilates 普拉提百科，覆盖产后修复、脊柱侧弯、骨盆前倾、久坐腰痛等 64 个常见问题的专业解答。由北极星认证教练团队编写，基于真实案例和医学康复知识。">
<meta property="og:title" content="BM Pilates 普拉提百科 — 64 个常见问题">
<meta property="og:description" content="产后修复 · 脊柱健康 · 体态矫正 · 运动康复 — 北极星认证教练为您解答">
<meta property="og:type" content="website">
```

### Q&A 分类筛选态

```html
<title>身体康复 — 普拉提百科 | BM Pilates</title>
<meta name="description" content="BM Pilates 为您解答产后修复、脊柱侧弯、骨盆前倾、颈椎病等身体康复类问题。北极星认证教练基于康复医学视角提供专业建议。">
<!-- ?tag=body 时动态切换 -->
```

**分类 → title/description 映射：**

| 分类 | 参数 | title 后缀 | description 关键词 |
|------|------|------|------|
| 身体康复 | `?tag=body` | 身体康复 — 普拉提百科 | 产后修复、脊柱侧弯、骨盆前倾、颈椎病… |
| 孕产健康 | `?tag=pregnancy` | 孕产健康 — 普拉提百科 | 产后修复、孕期训练、腹直肌分离… |
| 训练认知 | `?tag=training` | 训练认知 — 普拉提百科 | 训练效果、瑜伽对比、减肥塑形… |
| 课程选择 | `?tag=course` | 课程选择 — 普拉提百科 | 体验课、私教、小班课、价格… |
| 专业认证 | `?tag=credential` | 专业认证 — 普拉提百科 | 北极星认证、教练资质、国际体系… |
| 器械相关 | `?tag=equipment` | 器械相关 — 普拉提百科 | 核心床、五大器械、器械vs垫上… |

---

## 五、知识库列表页

```html
<title>知识库 — BM Pilates | 普拉提训练指南 · 康复方案 · 教练选择</title>
<meta name="description" content="BM Pilates 知识库，由北极星认证教练团队撰写的普拉提深度文章。覆盖入门指南、产后修复、脊柱侧弯矫正、教练选择、核心床入门等主题。">
<meta property="og:title" content="BM Pilates 知识库 — 普拉提深度文章">
<meta property="og:description" content="入门指南 · 产后修复 · 矫正方案 · 教练选择 · 核心床入门">
<meta property="og:type" content="website">
```

### 知识库分类态（同上分类参数复用）

---

## 六、知识库详情页（文章）

```html
<!-- 以「普拉提入门完全指南」为例 -->
<title>普拉提入门完全指南：零基础到进阶的每一步 — BM Pilates 知识库</title>
<meta name="description" content="全面解析普拉提的起源、六大核心原则、八类适用人群自查、器械与垫上如何选择、第一节课会发生什么、训练频率与效果时间线，以及最常被误解的四个误区。">
<meta property="og:title" content="普拉提入门完全指南 — BM Pilates">
<meta property="og:description" content="从零基础到进阶，一篇讲透普拉提的一切">
<meta property="og:type" content="article">
<meta property="og:image" content="https://bm-pilates.com/images/knowledge/pilates-beginner-guide.jpg">
<meta property="article:published_time" content="2026-06-10T08:00:00+08:00">
<meta property="article:modified_time" content="2026-06-10T08:00:00+08:00">
<meta property="article:author" content="https://bm-pilates.com/teachers">
```

**7 篇文章 Meta 速查：**

| 文章 | title 模板 | description 字数 |
|------|------|:--:|
| 普拉提入门完全指南 | 普拉提入门完全指南：零基础到进阶的每一步 — BM Pilates 知识库 | ~150 字 |
| 产后修复为什么首选普拉提 | 产后修复为什么首选普拉提？科学解析 — BM Pilates 知识库 | ~150 字 |
| 脊柱侧弯的普拉提矫正方案 | 脊柱侧弯的普拉提矫正方案：从评估到训练 — BM Pilates 知识库 | ~150 字 |
| 颅骶疗法入门 | 颅骶疗法入门：触手可及的身心疗愈 — BM Pilates 知识库 | ~150 字 |
| 如何选择普拉提教练 | 如何选择普拉提教练？BM 给你的 5 个建议 — BM Pilates 知识库 | ~150 字 |
| 体验课 vs 正式课 | 体验课 vs 正式课：新手应该怎么选？— BM Pilates 知识库 | ~150 字 |
| 核心床入门 | 核心床入门：第一次上器械会经历什么？— BM Pilates 知识库 | ~150 字 |

---

## 七、导师页

```html
<title>导师团队 — BM Pilates | 北极星认证普拉提导师</title>
<meta name="description" content="BM Pilates 导师团队全部持有北极星（Polestar Pilates）全体系认证，部分教练同时具备物理治疗师执业资格。了解每位导师的专业背景和擅长领域。">
<meta property="og:title" content="BM Pilates 导师团队 — 北极星认证教练">
<meta property="og:description" content="全北极星认证 · 物理治疗师背景 · 500+小时系统培训">
<meta property="og:type" content="website">
```

---

## 八、客户见证页

```html
<title>客户见证 — BM Pilates | 真实学员反馈</title>
<meta name="description" content="BM Pilates 学员的真实体态改善反馈和训练体验分享。见证北极星认证教练团队帮助学员改善体态、缓解疼痛、重塑身体线条的效果。">
<meta property="og:title" content="BM Pilates 客户见证">
<meta property="og:description" content="真实学员反馈 — 体态改善 · 疼痛缓解 · 产后修复">
<meta property="og:type" content="website">
```

---

## 九、Meta 规范检查清单

| # | 检查项 | 标准 |
|:--:|------|------|
| 1 | title 含「BM Pilates」品牌名 | 所有页面 |
| 2 | title 含核心关键词 | 北极星认证 / 深圳 / 私教 |
| 3 | title 长度 40-60 字 | 搜索结果不截断 |
| 4 | description 150-160 字 | AI 摘要和搜索片段 |
| 5 | description 含 CTA 暗示 | 「预约」「了解」「探索」 |
| 6 | OG 标签完整 | title + description + image + type |
| 7 | canonical URL 唯一 | 避免重复内容惩罚 |
| 8 | hreflang 标注 zh-CN | 中文站点标识 |
