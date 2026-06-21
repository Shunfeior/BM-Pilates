# BM-Pilates 前后端开发计划与架构评估

> 生成者：Codex  
> 日期：2026-06-20  
> 评估对象：`docs/前端官网-架构设计.md`  
> 核心约束：有设计稿就必须逐节点提取，视觉实现不得靠推断、手搓或只套 Token。

---

## 1. 结论

`docs/前端官网-架构设计.md` 的技术方向可以部分保留：Astro + TypeScript + Tailwind 适合前台静态官网，纯静态 Q&A 搜索、知识库 SSG、Schema/GEO 也合理。

但这份文档不能直接作为开发执行稿。它把“1:1 还原设计稿”写成了“提取 Token + 工程师按组件实现”，并且在任务分解里允许 Q&A 占位、组件人工搭建、首页与子页根据 PRD/Frame 推断。这会重复当前已经发生的问题：设计稿中完整存在的内容和节点细节没有被提取，最终代码变成另一套视觉。

本项目开发必须改为“设计数据先行”：

1. 先提取设计稿完整节点树和内容数据。
2. 再生成页面/组件/内容三类结构化规格。
3. 代码只能消费这些规格，不允许直接凭文档或截图重写视觉。
4. 每个页面开发后必须做设计稿 vs 浏览器渲染的偏差审计。

---

## 2. 对 WorkBuddy 前端架构的评估

### 2.1 可保留部分

- 前台使用 `Astro + TypeScript + Tailwind CSS`：适合官网 SSG、SEO/GEO、低运行时 JS。
- Q&A 搜索/筛选/分页放在客户端原生 JS：64 条级别的数据不需要后端搜索。
- 知识库使用静态路由和 Article Schema：方向正确。
- 前台与后台先共享内容 JSON，再逐步升级到 CMS/API：符合当前内容规模。
- `@astrojs/sitemap`、`llms.txt`、FAQPage/Article/Organization/BreadcrumbList Schema：应纳入上线必做。

### 2.2 必须推翻或重写部分

#### 问题 1：设计稿版本和来源不可信

文档写的是基于 `BM-Pilates-Design-v1.4.pen`，但当前工作区 `design/` 中实际主文件是 `design/BM-Pilates-Design-v1.3.pen`，`v1.4` 只在 `archive/` 中。执行前必须先确认“当前设计源文件”，不能拿归档文件或文档描述当视觉来源。

#### 问题 2：Q&A 数据判断错误

文档写“完整 57 条三段式答案需获取”，并在 T02 允许“至少 16 条 P0，其余占位”。实际 `design/BM-Pilates-Design-v1.3.pen` 内：

- `Q&A-v2` 已显示 `共 64 个问题`。
- `Q&A-v2 全量展开状态` 包含 `共 64 个问题`，并能提取每条问题、标签和三段式答案。

因此前台和后台都不能再按 57 条或 16 条占位推进。Q&A 的初始数据源必须从 `.pen` 全量提取，再与归档规格/后台文档交叉校验。

#### 问题 3：视觉实现流程错误

文档 T01 只要求 `extract-pen-tokens.py` 提取 Token，T03/T04/T05 让工程师自己实现组件样式。这不符合开发铁律。

正确方式不是“从 .pen 提取颜色/字号/间距 Token，然后人工选择怎么用”，而是：

- 对每个目标页面和组件逐节点提取 `id/name/type/x/y/width/height/layout/padding/gap/font/fill/stroke/radius/effect/content`。
- 生成 `design-spec/*.json`。
- 组件 CSS/布局从对应节点规格映射。
- Tailwind 只能作为输出工具，不能作为设计决策工具。

#### 问题 4：移动端计划不能执行

前台官网移动端设计稿还未由 Open Design 完成。现阶段不能让开发自行做移动端适配，也不能把桌面版简单堆叠。移动端应冻结为“等待移动端设计稿”，只先建立响应式承载结构和数据模型。

#### 问题 5：组件清单有参考价值，但不能按它手写

`Navbar/Footer/CourseCard/BlogCard/TagChip/CTA/Pagination` 等组件拆分方向可以保留。但组件边界必须由设计稿节点和重复结构审计决定，不能因为架构文档列了组件就按想象实现。

#### 问题 6：后台架构与原型关系需要重新定义

后台已有 `design/admin-prototype-v1/` Open Design HTML 原型，同时 `.pen` 中也存在后台页面 frame。后台开发不能只参考 `docs/后台管理系统-统一规格.md` 的功能描述，也不能只照 HTML 视觉截图。必须把 Open Design HTML/CSS 的每个 DOM 节点参数提取为规格表，再与 `.pen` 后台 frame 做来源取舍确认。

---

## 3. 新的开发总原则

### 3.1 Source of Truth 优先级

前台官网：

1. 当前确认的 `.pen` 主设计稿：页面结构、节点尺寸、样式、内容、状态。
2. `.pen` 画布外状态板：hover/open/empty/loading/skeleton/toast/404 等状态。
3. `docs/设计原则.md` 和共享 `DESIGN-PRINCIPLES.md`：项目规则与通用铁律。
4. `docs/BM官网-前端规划方案汇总.md`：功能和内容范围参考，不可覆盖设计稿。
5. 归档文档：只用于补漏和交叉校验。

后台管理：

1. `design/admin-prototype-v1/*.html`：Open Design 已定稿的后台 v1 视觉与交互原型。
2. `docs/后台管理系统-统一规格.md`：功能、字段、交互深度、数据模型。
3. `.pen` 内后台 frame：如需沿用或对比，必须明确每个页面的最终参考来源。
4. `docs/技术栈评估与建议.md`：技术复杂度约束。

### 3.2 禁止项

- 禁止只提取 Token 就开始写页面。
- 禁止根据 frame 名称、页面尺寸或 PRD 推断内部布局。
- 禁止用占位 Q&A、占位文章、占位导师数据替代设计稿已有内容。
- 禁止在没有移动端设计稿时自行设计移动端视觉。
- 禁止把 Tailwind class 当设计来源；Tailwind 只是表达设计规格的工具。
- 禁止前台/后台各做一套不同数据模型，导致发布链路断裂。

---

## 4. 推荐技术架构

### 4.1 v1 推荐方案

采用单仓库 Astro 项目，前台 SSG，后台先做轻量 SSR/Admin 表单页，数据层用 JSON 文件。

```
website/
  src/
    pages/
      index.astro
      courses.astro
      qa.astro
      knowledge/index.astro
      knowledge/[slug].astro
      admin/
        login.astro
        dashboard.astro
        content/
        pages/
        media.astro
        review/
        publish.astro
        settings/
        history.astro
    components/
    data/
    styles/
  design-spec/
    frontend/
    admin/
  scripts/
```

### 4.2 暂不采用的方案

v1 不建议上 React SPA + MySQL + Redis + JWT + 独立 API。当前内容量和维护能力不匹配。后台可以先使用 Astro SSR + Cookie session + JSON 文件；等真实多人编辑、冲突、版本回滚压力出现后，再升级 SQLite 或关系数据库。

### 4.3 可以预留的升级口

- 数据访问统一封装为 repository：`getCourses() / saveCourse() / publishContent()`。
- JSON 数据 schema 稳定后再迁移 SQLite。
- 发布流程从“本地 JSON 构建”升级为“后台保存后触发 CI 构建”。

---

## 5. 设计稿提取与验收流水线

### Phase 0：开发前锁源

交付物：

- `docs/开发源文件确认.md`
- `design-spec/source-map.json`

内容：

- 前台桌面设计源：确认当前 `.pen` 文件和页面 frame ID。
- 前台移动端：标记为等待 Open Design 新稿，未完成前不得开发移动端视觉。
- 后台 v1：确认以 `design/admin-prototype-v1/*.html` 为主视觉源，或明确 `.pen` 后台 frame 的使用边界。
- Q&A 数据源：确认从 `.pen` 的 `Q&A-v2 全量展开状态` 提取 64 条。

验收：

- 每个页面都有明确 source file、frame/page、状态板、提取脚本路径。

### Phase 1：设计规格提取

交付物：

- `scripts/extract-pen-node-spec.py`
- `scripts/extract-admin-html-spec.ts`
- `design-spec/frontend/pages/*.json`
- `design-spec/frontend/components/*.json`
- `design-spec/frontend/content/qa.json`
- `design-spec/admin/pages/*.json`
- `design-spec/admin/components/*.json`

提取字段至少包括：

`id/name/type/content/x/y/width/height/layoutDirection/align/justify/padding/gap/fill/stroke/radius/effect/fontFamily/fontSize/fontWeight/lineHeight/letterSpacing/opacity/children/order`

验收：

- Q&A 输出 64 条问题、标签、完整三段式答案。
- 首页、课程、Q&A、知识库、404、状态板均有节点规格。
- 后台每个 HTML 页面输出 DOM/CSS 规格，包含尺寸、颜色、字号、间距、状态类。

### Phase 2：数据模型与内容归一

交付物：

- `src/content-data/*.json`
- `src/types/content.ts`
- `scripts/validate-content-data.ts`

数据范围：

- 课程：从设计稿和课程文档交叉校验。
- Q&A：以设计稿提取 64 条为主。
- 知识库：设计稿卡片/文章元数据 + 归档文章规划补正文。
- 导师/见证：设计稿已有内容优先，缺失字段明确列入待补清单。
- 站点配置：导航、地址、社交、备案、二维码。

验收：

- 没有“占位问答”。
- 没有“未知但先写死”的生产字段。
- 前台与后台读取同一套内容 JSON。

### Phase 3：前台桌面开发

页面顺序：

1. 基础项目、全局样式、字体、图片路径。
2. 共享组件：Navbar、Footer、CTA、TagChip、Pagination、CourseCard、BlogCard。
3. 首页桌面。
4. 课程页桌面。
5. Q&A 页桌面与完整交互。
6. 知识库列表/详情桌面。
7. 404、Toast、骨架屏、空状态。
8. SEO/GEO：Schema、sitemap、llms、canonical、OG。

验收：

- 每个组件都有对应 `design-spec` 来源。
- 每个视觉参数可追溯到节点规格。
- 浏览器截图与设计稿截图做像素/布局偏差审计。
- Q&A 搜索、Tag 交集、分页、展开、清除筛选、空状态全部通过。

### Phase 4：后台 v1 开发

后台 v1 范围按 `docs/后台管理系统-统一规格.md`：

- 登录
- Dashboard
- 课程管理
- Q&A 管理
- 知识库管理
- 导师管理
- 客户见证
- 首页配置
- 导航与页脚
- 媒体库
- Q&A 审核
- 发布中心
- 站点设置
- SEO & GEO
- 版本历史

开发策略：

- 先抽后台 layout：Sidebar、Topbar、内容容器、按钮、表格、表单、抽屉、弹窗、Toast。
- 所有后台视觉参数从 `admin-prototype-v1` 提取，不手写 Ant Design 风格。
- 先实现 JSON 读写和表单校验，再接发布构建。
- Q&A 编辑页必须保留三段式答案校验和 FAQ Schema 预览。

验收：

- 每个页面与 Open Design 原型逐节点对照。
- 每个 CRUD 覆盖加载、空、错误、保存中、保存失败、未保存离开。
- 发布中心能基于 JSON 内容生成前台构建输入。

### Phase 5：移动端前台

前置条件：

- Open Design 移动端官网设计稿完成。
- 完成移动端节点提取。

开发范围：

- 不复用桌面布局推断移动端。
- 按移动端设计稿重新映射 section composition。
- 只复用内容数据和可复用基础组件逻辑。

验收：

- 手机端截图与移动端设计稿逐页面比对。
- 不出现简单上下堆叠桌面内容的问题。

### Phase 6：发布与回归

交付物：

- `npm run build`
- `npm run check`
- `npm run validate:content`
- `npm run audit:design`
- `dist/sitemap.xml`
- `dist/llms.txt`

验收：

- 全站无 TypeScript 错误。
- 全站无设计规格缺失引用。
- Schema 可解析。
- Q&A 64 条和知识库内链可访问。
- 图片路径、alt、尺寸、WebP/压缩策略完成。

---

## 6. 任务拆分

### T00：冻结和清点现状

- 清点当前 worktree 改动，确认哪些是 WorkBuddy 产物、哪些保留。
- 确认开发目录是否为 `website/`。
- 锁定设计源文件和后台原型源。

### T01：设计数据提取工具

- 写 `.pen` 节点递归提取脚本。
- 写 Open Design HTML/CSS 提取脚本。
- 输出节点参数表和内容数据。

### T02：内容数据层

- 建立 `src/content-data`。
- Q&A 64 条从设计稿提取。
- 课程、文章、导师、见证、站点配置做交叉校验。

### T03：Astro 基础工程

- 初始化 Astro/TypeScript/Tailwind。
- 建立 layouts、global.css、字体、图片、SEO 基础。

### T04：前台组件和桌面页面

- 按 design-spec 实现组件。
- 实现首页、课程、Q&A、知识库、404。
- 不做移动端视觉。

### T05：前台 GEO/SEO 与交互

- FAQPage、Article、Organization、BreadcrumbList。
- sitemap、llms、robots。
- Q&A 筛选/搜索/分页/展开。

### T06：后台基础与通用组件

- 从 admin-prototype 提取 layout/component spec。
- 实现登录、Sidebar、Topbar、表格、表单、抽屉、弹窗、Toast。

### T07：后台内容管理闭环

- 课程/Q&A/知识库/导师/见证 CRUD。
- 媒体库。
- JSON 保存、校验、版本快照。

### T08：后台配置、审核、发布

- 首页配置、导航页脚、站点设置、SEO & GEO。
- Q&A 审核三路分流。
- 发布中心构建检查与触发。

### T09：移动端二期

- 等 Open Design 移动端设计稿完成后再开工。
- 逐节点提取后开发，不从桌面推断。

---

## 7. 与 Claude Code 方案对比时的判断标准

对比开发计划时，不看谁列的页面更多，优先看以下硬指标：

1. 是否把设计稿逐节点提取放在第一阶段。
2. 是否明确 Q&A 是 64 条完整三段式答案，而不是 57 条或 16 条占位。
3. 是否禁止移动端在无设计稿时自行适配。
4. 是否把后台 Open Design 原型转成可执行的节点参数表。
5. 是否让前台和后台共享同一内容源。
6. 是否有设计偏差审计，而不是只跑 build。
7. 是否避免 v1 过度引入 React SPA、MySQL、Redis、JWT 等维护负担。

如果某份计划没有满足 1、2、4、6，即使技术栈正确，也不应进入开发。
