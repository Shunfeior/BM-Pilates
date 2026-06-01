# Design-Brief：BM 身心普拉提工作室 官网 v1.3

> **状态**：基于 `.pen` 文件实际设计反向编写，替代 AI 生成初版。
> **设计文件**：`BM-Pilates-Design-v1.3.pen`
> **设计风格**：全出血 Hero + 深色宣言区 + 精选课程展示（三幕式首页）
> **核心差异**：不再使用 Zigzag Bold Split 和 Funnel Sans。

---
## 快速跳转

| 章节 | 内容 |
|------|------|
| [1. 设计策略](#1-设计策略) | 为什么选择衬线字体 + 三阶绿色 |
| [2. 色彩系统](#2-色彩系统) | 完整 Token 表（亮色模式） |
| [3. 字体体系](#3-字体体系) | Noto Serif SC 作为品牌标题 |
| [4. 排版层级](#4-排版层级) | Type Scale + 字号 Token |
| [5. 间距系统](#5-间距系统) | 间距 Token |
| [6. 圆角系统](#6-圆角系统) | 圆角 Token |
| [7. 首页布局](#7-首页布局) | 三幕式结构 |
| [8. 组件库](#8-组件库) | 官网专项 + 通用组件 |
| [9. 响应式](#9-响应式) | 断点与降级策略 |

---
## 1. 设计策略

### 为什么不是 Zigzag Bold Split？

初版 AI 生成的 Zigzag Bold Split 强调「粗重紧凑的能量感」，与品牌内核的「安全、温和、专业」存在张力，且 Full-Bleed Hero 在高端 wellness 赛道中比 Zigzag 更符合「奢侈身体护理」品类的心智模式。

### 为什么用衬线字体？

Noto Serif SC 衬线标题传递「传统、严肃身体训练」而非「轻生活方式」。在 wellness 赛道中，绝大多数竞品使用无衬线 + 粉色/紫色系，BM 的墨绿 + 衬线组合形成差异化，精准匹配高付费意愿客群。

### 为什么是三阶绿色？

从单一 `accent.primary: #2D5E3A` 进化为 `primary`（装饰/交互亮色）→ `accent`（强调色）→ `ring`（最深品牌色）的三阶体系，实现从「装饰点缀」到「品牌主色」的层次递进。

---
## 2. 色彩系统

| Token | 色值 | 用途 |
|-------|------|------|
| `--background` | `#F5F3EE` | 页面主背景（暖奶油色） |
| `--foreground` | `#1B3A28` | 主文字（深墨绿） |
| `--primary` | `#9bce76` | 交互主色：按钮填充、装饰文字、链接色 |
| `--primary-foreground` | `#FFFFFF` | 深底上的白色文字 |
| `--accent` | `#4A8C5E` | 强调色：FloatTag 边框、hover 状态 |
| `--accent-foreground` | `#FFFFFF` | 强调色上的文字 |
| `--secondary` | `#C8DBBC` | 副背景：课程卡片渐变起点、Tag 标签背景 |
| `--secondary-foreground` | `#1B3A28` | Tag 标签文字 |
| `--muted-foreground` | `#4A6B52` | 辅助文字、课程卡片时长/方式信息 |
| `--card` | `#FFFFFF` | 卡片背景 |
| `--border` | `#D4DCD0` | 分割线、边框 |
| `--ring` | `#2D5E3A` | 最深绿 — 品牌主色、focus ring |
| `--popover-foreground` | `#1B3A28` | 弹窗前景文字（同 foreground） |

### 深色区块变量

| Token | 色值 | 用途 |
|-------|------|------|
| `color-bg-dark` | `#121212` | 品牌宣言区全出血深色背景 |

> **注意**：暗色模式 Token 已在组件库中预定义（`--background: #1A2A1E` 等），当前不实现，作为未来资产保留。

---
## 3. 字体体系

| 层级 | 字体 | 字重 | 用途 |
|------|------|------|------|
| **品牌标题** | Noto Serif SC | 700 | Hero 主标题、区块大标题、品牌名 Logo |
| **卡片标题** | Noto Serif SC | 700/600 | 课程卡片名称 |
| **正文** | Inter (`$font-family-body`) | 400 | 所有正文、描述文字、导航链接 |
| **英文标签** | Geist | 600 | 区块标签（如 "OUR PHILOSOPHY"）、编号 |
| **价格数字** | Inter | 700 | 课程卡片价格 |

### font-family 栈

```css
/* 品牌标题 */
font-family: "Noto Serif SC", "PingFang SC", "Microsoft YaHei", serif;

/* 正文（变量引用） */
font-family: "Inter", "Noto Sans SC", "PingFang SC", sans-serif;

/* 英文标签/编号 */
font-family: "Geist", sans-serif;
```

---
## 4. 排版层级

| Token | 值 | 实际使用 |
|-------|-----|---------|
| `--font-size-h1` | 80px | Hero 主标题「唤醒内在均衡 / 重塑身心」 |
| `--font-size-h2` | 60px | 品牌宣言标题「不只是普拉提 / 而是一种生活方式」 |
| `--font-size-h3` | 48px | 课程区标题「精选课程」 |
| `--font-size-h4` | 36px | 课程体系页标题「课程体系」 |
| `$font-size-lg` | 24px | 课程卡片价格 |
| `$font-size-md` | 20px | 课程卡片标题、Logo 文字 |
| `$font-size-base` | 16px | Hero 标签行、正文 |
| `$font-size-sm` | 14px | 辅助信息、导航链接、课程时长/方式 |
| `$font-size-xs` | 12px | Tag 标签文字 |

**Hero 标题规格**：80px / line-height 1.2 / letter-spacing 4px / weight 700  
**H2 标题规格**：60px / line-height 1.3 / letter-spacing 2px / weight 700  
**正文规格**：`$font-size-base` (16px) 或 18px / line-height 1.7-1.8

---
## 5. 间距系统

| Token | 值 | 应用 |
|-------|-----|------|
| `--space-xs` | 8px | Logo 内部间距、文字与 icon 间距 |
| `--space-sm` | 16px | 导航右侧元素间距、Tag 内 padding |
| `--space-md` | 24px | 课程卡片间距、按钮 padding |
| `--space-lg` | 48px | 区块内容 gap |
| `--space-xl` | 80px | 页面左右 padding、Hero 左栏缩进 |
| `--space-2xl` | 100px | 课程区上下 padding |

---
## 6. 圆角系统

| Token | 值 | 应用 |
|-------|-----|------|
| `--radius-none` | 0 | 无圆角（组件默认） |
| `--radius-m` | 16px | 中等圆角 |
| `--radius-pill` | 999px | 胶囊：导航链接容器、Tag 标签 |

**实际使用**：
- FloatTag：18px（硬编码，未使用 Token）
- Hero 区 CTA：22px（硬编码）
- Nav 导航栏容器：40px（硬编码）
- CourseCard Tag：20px（硬编码）

> **注意**：圆角当前多为硬编码值，建议后续统一使用 Token 引用。

---
## 7. 首页布局

### 三幕式结构

```
┌─────────────────────────────────────┐
│  Hero（900px）                       │
│  ├─ 全出血摄影背景                   │
│  ├─ 左栏 560px 文字列（80px left）   │
│  │   ├─ 标签行 "科学·专注·身心平衡"  │
│  │   ├─ 80px Noto Serif SC 标题      │
│  │   ├─ 495px 副标题                  │
│  │   ├─ 双 CTA（预约体验课+了解课程） │
│  │   └─ 社交证明 "2000+会员的信赖"    │
│  └─ 5 个 FloatTag（半透明+18px圆角）  │
│      散布在照片右半区                  │
├─────────────────────────────────────┤
│  品牌宣言（#121212 深色底）           │
│  ├─ "OUR PHILOSOPHY" 英文标签        │
│  ├─ 60px Noto Serif SC 标题          │
│  ├─ 680px 正文                        │
│  ├─ 右侧竖线 + leaf 图标装饰          │
│  └─ 英文引用 "Movement is medicine"   │
├─────────────────────────────────────┤
│  精选课程（#F5F3EE 浅底）            │
│  ├─ 区块标签 "OUR COURSES"           │
│  ├─ 48px 标题 "精选课程"              │
│  ├─ 左侧大卡片（562px）+ 右侧双列     │
│  │   ├─ 深绿遮罩 + 编号 + 课程名      │
│  │   └─ 价格 + 链接                   │
│  └─ "查看全部课程 →" 链接             │
└─────────────────────────────────────┘
```

### Hero 区规格
- 宽度：1440px / 高度：900px
- 左栏：560px / 左缩进 80px / 垂直居中排列 / gap 30px
- FloatTag：`#ffffff66` 半透明白底 / 圆角 18px / padding 6+18
- Nav：透明背景 + 玻璃态（`#f5f3ed1a` + 40px 圆角）

### 品牌宣言区规格
- 背景：`#121212` / 高度自适应
- 正文宽度：680px / 行高 1.8 / 字号 18px

### 课程区规格
- 背景：`#F5F3EE` / padding 100+80
- 大卡片：562px 高 / 深绿遮罩 `#09442aff` / 课程名 42px Noto Serif SC
- 小卡片：340px 宽 / 白色卡底 / 渐变图区 200px / padding 20

---
## 8. 组件库

### 官网专项组件

| 组件 | 位置 | 状态 |
|------|------|:--:|
| **FloatTag** | Hero 区右侧漂浮标签 | ✅ reusable |
| **CourseCard** | 课程卡片（3 列网格） | ✅ reusable |
| **Navbar** | 顶部导航栏 | ⚠️ 两实例主题色不同，暂未组件化 |

### 通用组件（来自 lunaris 设计系统）

Button/Default、Button/Secondary、Button/Ghost、Modal、Tooltip、Switch、Progress、Pagination、Textarea、Input、Select、Tab

> **注意**：通用组件多为仪表盘/看板向，仅 Button 系列在官网中使用。

### 计划新增组件（后续版本）

| 组件 | 用途 | 优先级 |
|------|------|:--:|
| SectionHeader | 区块标题 + 英文标签 + 描述 | P1 |
| TestimonialCard | 客户见证卡片 | P1 |
| InstructorCard | 导师介绍卡片 | P1 |
| QnAAccordion | Q&A 手风琴 | P2 |
| BlogCard | 博客摘要卡片 | P2 |

---
## 9. 响应式断点

| 断点 | 说明 |
|------|------|
| 桌面 ≥ 1024px | 标准布局，3 列课程卡片 |
| 平板 768-1023px | Hero 左栏缩窄，2 列卡片 |
| 手机 < 768px | Hero 左栏全宽叠加在照片上，1 列卡片 |

> **当前状态**：`.pen` 文件持续迭代中（v1.3），响应式设计待后续实现。

---
## 10. 设计决策记录

| 决策 | 原方案 | v1.3 实际 | 理由 |
|------|--------|-----------|------|
| 品牌标题字体 | Funnel Sans Extra Bold | Noto Serif SC 衬线 | 传递「专业训练」而非「轻 wellness」 |
| 核心布局 | Zigzag Bold Split | 全出血 Hero + 深色宣言区 | Hero 在 wellness 赛道更符合奢侈品类心智 |
| 色彩体系 | 单一 `accent.primary` | 三阶绿色（primary/accent/ring） | 从装饰到品牌的层次递进 |
| 暗色模式 | 计划实现 | 延后，Token 已预留 | 亮色模式足以验证品牌调性 |
| 英文标题字体 | Inter | Geist（标签）+ Inter（正文） | Geist 更适合短标签/编号 |

---

> **关于 `.pen` 文件**：设计文件为纯 JSON 格式，可直接编辑。变量分为两套：`--` 前缀（来自 lunaris 组件库）和自定义变量（`$` 引用）。v1.3 已完成变量清理，删除了 14 个重复/未使用变量，新增了标题字号、间距、字体 Token。
