# BM-Pilates v1.3 高优问题修复方案

> 基于 2026-06-02 深度审计数据生成，含精确节点 ID、当前值 → 目标值映射

---

## 问题概览

| # | 问题 | 严重程度 | 涉及节点数 | 修复难度 |
|:--:|------|:--:|:--:|:--:|
| 1 | Token 命名规范不一致 | 架构级 | 10 个变量 + 196 次引用 | ⭐⭐ |
| 2 | 字号硬编码 74% | 数据量大 | 580 个文本节点 | ⭐⭐⭐ |
| 3 | 颜色偏离品牌色系 | 视觉一致 | 29 个节点 | ⭐⭐ |
| 4 | Navbar 未组件化 | 维护隐患 | 5 个独立实例 | ⭐⭐ |

---

## 1. Token 命名规范不一致

### 现状分析

设计稿存在 **两套独立的字号 Token 命名体系**，在同一个 `variables` 字典中混用：

#### 体系 A：无前缀（自定义体系）

| Token | 数值 | 引用次数 |
|-------|:--:|:--:|
| `font-size-xs` | 12px | 18 |
| `font-size-sm` | 14px | **64** |
| `font-size-base` | 16px | 52 |
| `font-size-md` | 20px | 40 |
| `font-size-lg` | 24px | 17 |

#### 体系 B：双横线前缀（Lunaris Design System 风格）

| Token | 数值 | 引用次数 |
|-------|:--:|:--:|
| `--font-size-h1` | 80px | 0 |
| `--font-size-h2` | 60px | 0 |
| `--font-size-h3` | 48px | **2** |
| `--font-size-h4` | 36px | **3** |

#### 额外未使用的 Token

- `--font-caption`、`--font-chinese-body`、`--font-chinese-heading` — 定义了但文本节点从未引用

#### 节点引用分布

```
$font-size-sm     ×64  (体系A — 正文小字)
$font-size-base   ×52  (体系A — 正文)
$font-size-md     ×40  (体系A — 小标题)
$font-size-xs     ×18  (体系A — 辅助文字)
$font-size-lg     ×17  (体系A — 大标题)
$--font-size-h4   ×3   (体系B — section heading)
$--font-size-h3   ×2   (体系B — page heading)
```

### 问题本质

两套体系能共存是因为 Pencil 的 `$` 引用是字符串匹配——`$font-size-md` 和 `$--font-size-h3` 没冲突。但开发阶段会变成：

```css
:root {
  --font-size-md: 20px;     /* 体系A */
  --font-size-h3: 48px;     /* 体系B，命名模式不一致 */
}
```

同一个 CSS 变量系统中有两种命名逻辑，维护时会困惑。

### 修复方案

**策略：统一为双横线前缀 `--font-*`（匹配 CSS 自定义属性命名惯例）**

#### Step 1：重命名变量（在 variables 字典中）

| 旧名 | 新名 | 值 |
|------|------|:--:|
| `font-size-xs` | `--font-size-xs` | 12px |
| `font-size-sm` | `--font-size-sm` | 14px |
| `font-size-base` | `--font-size-base` | 16px |
| `font-size-md` | `--font-size-md` | 20px |
| `font-size-lg` | `--font-size-lg` | 24px |
| `font-family-body` | `--font-family-body` | _(不变)_ |

#### Step 2：批量替换所有文本节点的 fontSize 引用

```json
// 共计 191 处替换：
"$font-size-xs"    → "$--font-size-xs"     (18 处)
"$font-size-sm"    → "$--font-size-sm"     (64 处)
"$font-size-base"  → "$--font-size-base"   (52 处)
"$font-size-md"    → "$--font-size-md"     (40 处)
"$font-size-lg"    → "$--font-size-lg"     (17 处)
```

#### Step 3：清理未使用的变量

移除 `--font-caption`、`--font-chinese-body`、`--font-chinese-heading`，除非后续有使用计划。

### 自评

- ✅ 最小风险：纯文本搜索替换，"$font-size-" → "$--font-size-"
- ⚠️ 注意点：需要同时改 `variables` 字典和所有节点 `fontSize` 字段
- ⚠️ 注意点：`$font-size-xs` 在 Pencil JSON 中是字符串，直接全局替换即可，不涉及 ID 变更

---

## 2. 字号硬编码 — 580 处

### 现状

```
Token 引用:  196 次 (25.3%)
硬编码:      580 次 (74.7%)  ← 需要修复
─────────────────────────
总计:        776 个文本节点
```

### 按数值分组 + 映射方案

#### 可直接映射到已有 Token 的字号

| 硬编码值 | 次数 | 应映射到 | Token 值 | 需新增Token |
|----------|:---:|----------|:--:|:--:|
| **12px** | 47 | `$--font-size-xs` | 12 | 否 |
| **14px** | 306 | `$--font-size-sm` | 14 | 否 |
| **16px** | 88 | `$--font-size-base` | 16 | 否 |
| **20px** | 8 | `$--font-size-md` | 20 | 否 |
| **24px** | 13 | `$--font-size-lg` | 24 | 否 |
| **36px** | 1 | `$--font-size-h4` | 36 | 否 |
| **48px** | 3 | `$--font-size-h3` | 48 | 否 |
| **60px** | 1 | `$--font-size-h2` | 60 | 否 |
| **80px** | 1 | `$--font-size-h1` | 80 | 否 |
| | | | | |
| **小计** | **468** | | | |

#### 无现成 Token、需新增的字号

| 硬编码值 | 次数 | 语义 | 建议新Token | 建议值 |
|----------|:---:|------|-------------|:--:|
| 11px | 9 | 训练时长徽章 | `--font-size-2xs` | 11 |
| **13px** | **35** | 区块英文标签、注释 | `--font-size-xs` 需要调整？或新增 `--font-size-2xs` | _见下文_ |
| 15px | 3 | CTA 按钮文字 | 合并到 `--font-size-base` (16px) | 16 |
| **18px** | **47** | 课程卡标题、Q&A 问题 | **`--font-size-body-lg`** | 18 |
| 25px | 1 | 课程描述 | `--font-size-md` (20px) 或保留 | _待决_ |
| 26px | 3 | 课程card标题 | 合并到 `--font-size-lg` (24px) | 24 |
| 30px | 3 | 价格 | 合并到 `--font-size-lg` (24px) | 24 |
| 32px | 4 | 大数字(01,02...) | **`--font-size-display`** | 32 |
| 38px | 1 | 英文slogan | `--font-size-h3` (48px) 或保留 | _待决_ |
| 40px | 1 | 价格 | 合并到 `--font-size-h4` (36px) | 36 |
| 42px | 4 | Hero内标题 | **`--font-size-hero`** | 42 |
| 50px | 1 | 导师标题 | `--font-size-h2` (60px) | 60 |

### 字号体系完整建议

```
--font-size-2xs:  11px   ← 新增（徽章/极小辅助）
--font-size-xs:   12px   (已有)
--font-size-sm:   14px   (已有)
--font-size-base: 16px   (已有)
--font-size-md:   20px   (已有)
--font-size-lg:   24px   (已有)
--font-size-xl:   28px   ← 新增（填补 24-32 空档）
--font-size-display: 32px ← 新增（序数大字）
--font-size-h4:   36px   (已有)
--font-size-h3:   48px   (已有)
--font-size-h2:   60px   (已有)
--font-size-h1:   80px   (已有)
```

这样从 11 到 80 形成完整梯队，所有硬编码值都能映射。

### 特殊情况的处理

#### 13px → 怎么办？

13px 出现 35 次，集中在英文标签（"OUR PHILOSOPHY"、"OUR COURSES"）和注释文字。这个字号不在任何一个标准 Web 字号体系中。两个选择：

| 方案 | 做法 | 优劣 |
|------|------|------|
| A | 创建一个 `--font-size-2xs: 13` Token | 精确还原设计，但 token 体系多了个 "半像素" 字号 |
| B | 向上合并到 14px (`--font-size-sm`) | Token 体系更干净，视觉差异微小 |

**建议方案 B**：13px → 14px，肉眼几乎不可感知，减少一个边缘 Token。

#### 18px → 特殊处理

18px 出现 47 次，是最常见的硬编码值之一。它有自己的语义角色：课程卡片标题、Q&A 问题标题、CTA 区块文字。不是正文字号（16），也不是标题字号（20+）。建议新增：

```
--font-size-body-lg: 18px
```

#### 11px → 保留为设计意图

9 处 11px 用于训练时长徽章（"3 个月"、"6 个月"），这个极度微小的文字是专门的 UI 元素（徽章/标签），不应合并到 12px。新增：

```
--font-size-2xs: 11px
```

#### Lunaris Design System 页面的 14px/16px

那 228 个 Design System 页面的硬编码不影响最终产品页——它们是第三方组件库。**不需要修复**，但如果你在用 Lunaris 做规范参考，应该让它自己的字体统一到 Token。

### 批量替换脚本策略

```python
# 伪代码
for node in all_text_nodes:
    fs = node["fontSize"]
    if fs in {11, 12, 13, 14, 15, 16, 18, 20, 24, 30, 32, 36, 40, 42, 48, 50, 60, 80}:
        node["fontSize"] = FONT_SIZE_MAP[fs]  # → "$--font-size-*"
```

### 自评

- ✅ 468 处可直接映射到已有 Token（无歧义）
- ⚠️ 约 112 处需要设计决策（合并 vs 新Token）
- ⚠️ Lunaris DS 页面约 200 处硬编码不需要改（第三方库）
- ✅ 完成后 Token 引用率从 25% → **95%+**

---

## 3. 颜色偏离品牌色系

### 精确定位数据

| 颜色 | 次数 | 节点 | 页面 | 问题描述 |
|------|:--:|------|------|----------|
| `#B8860B` | 2 | MPRqw, dZjkm | 首页 | 「6 个月」训练时长徽章 — 暗金色 |
| `#4A6FA5` | 1 | UxiwJ | 首页 | 「4 个月」训练时长徽章 — 蓝色 |
| `#6B7280` | 2 | g2CCM, rTz4K | 首页 | "OUR COURSES"、"FROM OUR BLOG" section label |
| `#9CA3AF` | 11 | ajbRCa, Wgb2ui, DBuQAm 等 | Q&A-v2, Q&A-v2-空状态 | 搜索/表单 placeholder 文字 |
| `#C8DBBC` | 9 | mDwPN, orX7u 等 | 首页 | 课程描述文字、装饰椭圆 |

### 逐个修复方案

#### `#B8860B` → 品牌色系

| 节点ID | 内容 | 当前色 | 替换方案 |
|--------|------|--------|----------|
| MPRqw | "6 个月" | `#B8860B` | `$--accent` (`#4A8C5E`) — 正向信息 |
| dZjkm | "6 个月" | `#B8860B` | `$--accent` |

暗金色不属于品牌色。训练时长是正向卖点，用强调绿 `$--accent` 更合适。

#### `#4A6FA5` → 品牌色系

| 节点ID | 内容 | 当前色 | 替换方案 |
|--------|------|--------|----------|
| UxiwJ | "4 个月" | `#4A6FA5` | `$--accent` |

蓝色同样不符合品牌色系。与其他时长统一为 `$--accent`。

#### `#6B7280` → 语义化

| 节点ID | 内容 | 当前色 | 替换方案 |
|--------|------|--------|----------|
| g2CCM | "OUR COURSES" | `#6B7280` | `$--muted-foreground` (Light: `#4A6B52`) |
| rTz4K | "FROM OUR BLOG" | `#6B7280` | `$--muted-foreground` |

这两个是 section label 灰色文字，用 `$--muted-foreground` 替代。注意：`$--muted-foreground`（Light `#4A6B52`）比 `#6B7280` 更偏绿，符合品牌暖色调；如需中性灰效果，可在 variables 中新增 `$--color-muted` Token。

#### `#9CA3AF` → `$--muted-foreground`

| 节点ID | 页面 | 内容 |
|--------|------|------|
| ajbRCa | Q&A-v2 | "搜索问题..." |
| Wgb2ui | Q&A-v2 | "昵称（选填）" |
| DBuQAm | Q&A-v2 | "写下你的问题..." |
| isvyD5 | Q&A-v2 | CTA subtitle |
| MycEY4 | Q&A-v2-空状态 | "搜索问题..." |
| gwnbEa | Q&A-v2-空状态 | "昵称（选填）" |
| Se8gOb | Q&A-v2-空状态 | "写下你的问题..." |
| VOqTvR | Q&A-v2-空状态 | CTA subtitle |
| QFrgT | 首页 | "02" (序号) |
| ayWaO | 首页 | "03" (序号) |
| Fm5cA | 首页 | "04" (序号) |

共 11 处，全部是 placeholder / 辅助文字。统一替换为 `$--muted-foreground`。

#### `#C8DBBC` → 评估

9 处 `#C8DBBC` 是浅绿色，用于课程描述文字（`mDwPN`、`orX7u` 等）和装饰椭圆（`i2vME`、`x5rCg`）。这个颜色本质上是 `#9BCE76`（primary）的变浅版本，色调上符合品牌色系。但在 variables 中没有对应 Token。

| 方案 | 做法 |
|------|------|
| A | 新增 `--color-muted-accent` Token，值 `#C8DBBC` |
| B | 替换为更浅的 primary 变体 |

**建议方案 A**：保留这个颜色，但给它一个语义化 Token。

### 新增 Token 汇总

```
--color-muted-accent: #C8DBBC
--color-duration-badge: $--accent  (或直接用 $--accent)
```

### 自评

- ✅ `#B8860B`、`#4A6FA5` 2 个明确异常色 → 直接替换
- ✅ `#9CA3AF` 11 处 placeholder → 统一替换为 `$--muted-foreground`
- ⚠️ `#6B7280` → 替换色值略不同，需要视觉确认
- ⚠️ `#C8DBBC` → 色调整体合理但无 Token，建议新增

---

## 4. Navbar 未组件化

### 现状

5 个页面各有独立 Navbar，结构 **完全一致**：

| 页面 | Navbar ID | 子节点结构 | 颜色模式 |
|------|-----------|-----------|:--:|
| 首页 | FqTOU | logo + links(5) + right(EN + CTA) | `$--primary-foreground` |
| 课程体系 | VUyXs | logo + links(5) + right(EN + CTA) | `$--foreground` |
| 课程体系-v2 | oiVgRV | logo + links(5) + right(EN + CTA) | `$--foreground` |
| Q&A-v2 | nfAhfT | logo + links(5) + right(EN + CTA) | `$--foreground` |
| Q&A-v2-空状态 | elSn3l | logo + links(5) + right(EN + CTA) | `$--foreground` |

每个实例结构：
```
Component/Navbar (1440 × auto, padding=[16,80], fill=transparent)
├── frame:logo
│   └── text:logo-text → "BM身心普拉提" ($--font-size-md)
├── frame:links
│   ├── text → "课程"
│   ├── text → "导师"
│   ├── text → "客户见证"
│   ├── text → "Q&A"
│   └── text → "知识库"
└── frame:right
    ├── text → "EN" ($--font-size-sm)
    └── frame:Component/Button/Primary
```

首页与其他页面的唯一差异：
- 首页：`fill=$--primary-foreground`（因 Hero 背景深色，文字需浅色）
- 其他页：`fill=$--foreground`（浅色背景 + 深色文字）

### 修复方案

**Step 1：选一个 Navbar 作为组件母版**

选 `oiVgRV`（课程体系-v2，最新的结构），设置 `reusable: true`。

**Step 2：给母版定义 `active-link` 属性（可通过 override 切换高亮）**

每个页面的活跃链接不同，Navbar 需要知道「当前页面」来高亮对应导航项。两种做法：

| 方案 | 做法 | 优劣 |
|------|------|------|
| A（推荐） | 组件内不做高亮 — 每个页面用 `ref` + 各自 override `fill` 来标记活跃项 | 灵活，Pencil 原生支持 |
| B | 用 variable modes 控制（Light=首页高亮"课程"，Dark=高亮"导师"） | 只能 2 状态，不适合 5 个页面 |

**Step 3：替换各页面 Navbar**

```
首页：      删除 FqTOU，插入 ref→Navbar组件，override 所有文字 fill=$--primary-foreground
课程体系：  删除 VUyXs，插入 ref→Navbar组件（默认 fill=$--foreground 即可）
课程体系-v2：已有 oiVgRV 作为母版，无需操作
Q&A-v2：    删除 nfAhfT，插入 ref→Navbar组件
Q&A-v2-空： 删除 elSn3l，插入 ref→Navbar组件
```

**Step 4：活跃状态实现**

以「课程体系-v2」页面为例：
```javascript
// 伪代码：组件实例 override
navbar = I("课程体系-v2-page", {type: "ref", ref: "Navbar组件"})
// 不需要额外操作，links 默认都是 $--foreground
// 如果要高亮"课程"：
U(navbar + "课程-link", {fill: "$--primary"})
```

### 修改后首次验证（必须做）

修改后逐页截图对比确认：
- [ ] 首页 Navbar 文字颜色 = 浅色（`$--primary-foreground`）
- [ ] 其他页面 Navbar 文字颜色 = 深色（`$--foreground`）
- [ ] 所有 5 个导航链接文字一致
- [ ] Logo 文字「BM身心普拉提」一致
- [ ] 按钮位置一致
- [ ] Padding [16, 80] 一致

### 自评

- ✅ 结构 100% 一致，组件化无技术障碍
- ⚠️ 仅颜色差异 → 用 ref override 解决
- ⚠️ 需要活跃链接高亮逻辑（待确认是否当前需要）
- ✅ 从 5 个独立节点 → 1 个组件 + 5 个实例，后续改导航链接只需改 1 处

---

## 执行优先级排序

| 顺序 | 修复项 | 原因 |
|:--:|--------|------|
| **1st** | Token 命名统一（Issue 1） | 先统一规范，后续所有修复都在这个基础上做 |
| **2nd** | Navbar 组件化（Issue 4） | 节点操作独立，不影响字体/颜色，可并行 |
| **3rd** | 字号 Token 化（Issue 2） | 依赖 Issue 1 的新 Token 名 |
| **4th** | 颜色修复（Issue 3） | 节点级精确替换，可最后做 |

---

## 风险评估

| 风险 | 影响 | 缓解措施 |
|------|------|----------|
| 全局 Token 重命名导致遗漏 | 部分节点引用旧名，渲染异常 | 先做全站 grep 确认所有 `$font-size-` 出现位置 |
| 字号合并（13→14）视觉差异 | 英文标签字号微调 | 先截图对比，确认可接受再做 |
| Navbar ref 替换后布局错位 | 页面顶部留白变化 | 逐页验证截图 |
| 颜色替换后对比度不足 | 无障碍合规风险 | 替换后检查 WCAG AA 对比度 |

---

**分析完成时间**：2026-06-02  
**涉及脚本**：`/tmp/deep_audit_v2.py`
