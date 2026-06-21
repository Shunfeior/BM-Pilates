# BM-Pilates 官网 — 开发计划（融合版）

> 项目：BM身心普拉提工作室 官网（前端 + 后台管理）
> 版本：融合版 v1.0（DEV-PLAN + Codex 评估融合）
> 生成日期：2026-06-20
> 原始文档：DEV-PLAN.md（Claude Code）、Codex-前后端开发计划与架构评估.md（Codex）均已归档至 archive/

---

## 开发铁律

以下 7 条禁止项贯穿全部阶段，任何 PR 违反其中任一条均不予合并：

1. **禁止只提取 Token 就开始写页面。** Token 只是颜色/字号/间距的命名，不等于布局、不等于组件结构。必须逐节点提取完整规格（23 字段）后才能写组件代码。
2. **禁止根据 frame 名称、页面尺寸或 PRD 推断内部布局。** Frame 名和页面尺寸只能定位页面，不能用来猜测内部节点排列、间距、层级。
3. **禁止用占位 Q&A、占位文章、占位导师数据替代设计稿已有内容。** 设计稿中完整存在的内容数据（64 条 Q&A、9 门课程、7 篇文章、导师、见证等）必须从设计稿全量提取，不得用占位符或假数据替代。
4. **禁止在没有移动端设计稿时自行设计移动端视觉。** 移动端开发冻结至 Open Design 交付移动端设计稿。在此之前，不得从桌面版推断移动端布局，不得做"简单的上下堆叠适配"。
5. **禁止把 Tailwind class 当设计来源；Tailwind 只是表达设计规格的工具。** 设计决策来自设计稿节点规格，Tailwind class 只是把规格翻译成 CSS 的输出手段。不能因为"Tailwind 有这个 class"就认为设计稿里也有对应的视觉。
6. **禁止前台/后台各做一套不同数据模型，导致发布链路断裂。** 前台和后台必须共享同一套内容数据 JSON，后台编辑 → JSON 写入 → 前台构建读取，是一条完整闭环。
7. **禁止跳过设计稿逐节点提取直接写组件代码。** 每个视觉参数（尺寸/坐标/颜色/字号/间距/圆角/阴影/布局方向等）必须可追溯到设计稿节点规格，不得凭经验或截图估算。

---

## Source of Truth —— 两条平行独立轨道

**重要：前台和后台是两套独立的视觉标准和体系，不是优先级层级关系。两条轨道各自对标各自的设计稿，互不干扰，不存在谁优先于谁。**

### 前台轨道

- **设计源**：`design/BM-Pilates-Design-v1.3.pen`（Penpot 格式，2.5MB，59 个顶层 frame）
- **提取方式**：逐节点提取 23 个字段 → 生成 `design-spec/frontend/*.json`
- **验收标准**：高保真还原——每个视觉参数与 .pen 节点规格像素级一致
- **辅助参考**：
  - `docs/设计原则.md` 和共享 `DESIGN-PRINCIPLES.md`：项目规则与通用铁律
  - `docs/BM官网-前端规划方案汇总.md`：功能和内容范围参考，不可覆盖设计稿
  - 归档文档：只用于补漏和交叉校验
- **移动端**：标记为等待 Open Design 新稿，未完成前不得开发移动端视觉

### 后台轨道

- **设计源**：`design/admin-prototype-v1/*.html`（Open Design 生成，16 个 HTML 文件）
- **提取方式**：逐 DOM 节点提取 CSS 参数（颜色/字号/间距/圆角/阴影/布局等）→ 生成 `design-spec/admin/*.json`
- **验收标准**：功能逻辑闭环、视觉合理即可——与 admin-prototype HTML 逐 DOM 节点对照
- **辅助参考**：
  - `docs/后台管理系统-统一规格.md`：功能、字段、交互深度、数据模型
  - `docs/技术栈评估与建议.md`：技术复杂度约束

### 共享层

- **前台和后台共享同一套内容数据 JSON**（`website/src/content-data/*.json`）
- 后台编辑内容 → 写入 JSON → 前台构建读取 JSON → 生成静态页面

---

## 总体架构决策

- **前端**：Astro 5 SSG + Tailwind CSS 4 + TypeScript 5.9，纯静态输出
- **后台**：Astro SSR（2个管理页面 + 1个 POST 保存端点） + Cookie Session + JSON 文件持久化
- **数据层**：`website/src/content-data/*.json` 文件（前端 import，后端 fs.writeFileSync 写入），取代现有的 `src/data/*.ts`。存储位置在 Astro 项目内，更符合约定。
- **无 React / 无 MySQL / 无 Redis / 无 JWT / 无独立 API 服务**
- **前台设计稿参照**：`design/BM-Pilates-Design-v1.3.pen`（Penpot 格式，纯 JSON 文件，Python `json.load()` 可直接解析），每个组件必须从中逐节点提取 23 个字段规格
- **后台设计稿参照**：`design/admin-prototype-v1/*.html`（Open Design 生成），每个组件必须从中逐 DOM 节点提取 CSS 视觉参数
- **设计稿提取字段**（23 个）：`id / name / type / content / x / y / width / height / layoutDirection / align / justify / padding / gap / fill / stroke / radius / effect / fontFamily / fontSize / fontWeight / lineHeight / letterSpacing / opacity / children / order`
- **Tailwind 定位**：Tailwind 只能作为输出工具，不能作为设计决策工具。所有设计决策来自设计稿节点规格，Tailwind class 只是把规格翻译成 CSS 的手段。
- **移动端**：推迟到 Open Design 交付移动设计稿后再做，当前仅桌面版（>=1280px）。禁止从桌面版推断移动端视觉。
- **Q&A 数据**：64 条完整条目（设计稿标签明确写"共 64 个问题"），三段式回答（简要结论 -> 科学解释 -> 行动建议），从 .pen 的"Q&A-v2 全量展开状态"画板提取
- **暗色模式/双语策略**：架构从 Phase 2 就准备好（所有颜色用 CSS 变量 `var(--color-xxx)`、所有文字用 i18n 键 `t('key')`），暗色色值和英文翻译放最后一个 Phase（Phase 7）。做好了就加开关上线，做不好就不加开关，亮色/中文零风险。
- **图片存储**：提案阶段使用本地 `/images/` 路径，后续接入腾讯 COS
- **搜索**：fuse.js 客户端全文搜索（QA + 知识库）
- **分析**：Umami（Docker 单容器，提案阶段暂不部署）
- **已有资产说明**：
  - `design/p9v3c2_node.json`（271KB）：从 .pen 导出的"lunaris: design system components / Light"画板节点（592 节点、102 个可复用组件），可当"组件字典"参考，不包含页面布局，不能替代完整提取
  - `code/` 目录下的 Python 脚本：之前用来建造和修改 .pen 的脚本，证明 .pen 就是纯 JSON，`json.load()` 可直接读取，`find_node()` 函数模式可复用来写提取脚本
  - .pen 解析不存在风险，不需要 fallback 方案

---

## Phase 0：锁源与清点（Lock Source & Inventory）

> 目标：在开始任何提取和开发之前，确认所有设计源的版本和位置，清点已有代码资产的处置决策，冻结移动端。这是所有后续工作的前置条件。

### 0.1 确认前台设计源文件

- **描述**：确认 `design/BM-Pilates-Design-v1.3.pen` 为前台权威设计源。`archive/BM-Pilates-Design-v1.4.pen`（1.7MB，45 个 frame）已归档且内容更少，非当前权威源。记录 v1.3 中各页面的 frame ID 和名称。
- **⚠️ .pen 文件结构分类（提取脚本必须识别）**：.pen 中的顶层 frame 分为以下几类，提取脚本必须分类处理，不能一刀切遍历：
  1. **前台页面设计稿**（提取目标）：首页、课程体系、Q&A、知识库列表/详情等实际页面 frame——这是 Phase 1.1 的提取对象
  2. **组件库页面**（参考，不作为页面提取）：`lunaris: design system components / Dark`、`lunaris: design system components / Light`、`BM Components`——存放可复用组件定义，可当"组件字典"参考，但不是页面布局
  3. **散落的独立父组件 frame**（参考）：零散放置在画布上的可复用组件（如 Navbar、Footer、CourseCard 的独立副本），需识别并归类为组件参考，不当作独立页面
  4. **交互注释 Flex Layout**（过滤）：大量散落的 Flex Layout 节点是交互注释/说明性标注，不是视觉元素，提取脚本必须过滤掉，不纳入 design-spec
  5. **交互状态补充画板**：包含 Q&A 全量展开状态等（见 0.5），作为内容数据源，不作为页面布局提取
  6. **已删除的移动端草稿**：用户已在 .pen 中删除了移动端视觉草稿 frame，当前 .pen 不含移动端设计
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（确认源）
  - `design-spec/source-map.json`（新建，记录页面 frame 映射 + frame 分类标记）
- **依赖**：无
- **验收标准**：
  - [ ] v1.3 确认为唯一前台设计源
  - [ ] v1.4 明确标记为归档，不再引用
  - [ ] source-map.json 记录所有顶层 frame 的名称、ID 和**分类标记**（page-design / component-library / standalone-component / annotation / interaction-state）
  - [ ] 确认移动端草稿 frame 已删除，当前 .pen 不含移动端设计
  - [ ] 3 个组件库页面（lunaris Dark/Light、BM Components）标记为 component-library
  - [ ] 散落的 Flex Layout 交互注释识别并标记为 annotation
- **优先级**：P0

### 0.2 确认后台视觉源

- **描述**：确认 `design/admin-prototype-v1/*.html`（16 个 HTML 文件）为后台唯一视觉源。每个 HTML 文件包含完整 CSS Token 定义和内联样式。
- **涉及文件**：
  - `design/admin-prototype-v1/*.html`（确认源）
  - `design-spec/source-map.json`（补充后台页面映射）
- **依赖**：无
- **验收标准**：
  - [ ] 16 个 HTML 文件全部确认存在
  - [ ] 明确以 admin-prototype-v1/*.html 为唯一后台视觉源，不使用 .pen 中的后台 frame
- **优先级**：P0

### 0.3 清点已有代码资产

- **描述**：清点 `website/` 目录下已有 Astro 项目的处置决策。保留 Astro 项目骨架（astro.config.mjs / tsconfig.json / package.json / 目录结构），废弃所有组件代码（`src/components/**/*.astro`）和 `src/data/*.ts`（这些是 AI 手搓的视觉，Q&A 仅 26 条占位数据，不符合设计稿规格）。
- **涉及文件**：
  - `website/`（审计目录）
  - `design-spec/source-map.json`（记录处置决策）
- **依赖**：无
- **验收标准**：
  - [ ] 保留清单：astro.config.mjs、tsconfig.json、package.json、目录结构
  - [ ] 废弃清单：src/components/**/*.astro、src/data/*.ts
  - [ ] 废弃代码标记为 deprecated，不删除，Phase 2 完成后清理
- **优先级**：P0

### 0.4 清点已有设计资产

- **描述**：清点 `design/p9v3c2_node.json`（271KB，592 节点、102 个可复用组件）和 `code/` 目录下 Python 脚本的复用价值。p9v3c2_node.json 可当"组件字典"参考但不包含页面布局；code/ 下的 Python 脚本证明 .pen 是纯 JSON，`find_node()` 函数模式可复用来写提取脚本。
- **涉及文件**：
  - `design/p9v3c2_node.json`（审计）
  - `code/*.py`（审计）
  - `design-spec/source-map.json`（记录资产清单）
- **依赖**：无
- **验收标准**：
  - [ ] p9v3c2_node.json 标记为"组件字典参考，不含页面布局，不可替代完整提取"
  - [ ] code/ 下脚本的 find_node() 模式记录为提取脚本参考
  - [ ] 确认 .pen 是纯 JSON，Python json.load() 可直接解析，不需要 fallback
- **优先级**：P0

### 0.5 Q&A 数据源确认

- **描述**：确认 Q&A 全量数据（64 条）在 .pen 的"Q&A-v2 全量展开状态"画板中（位于"交互状态补充画板"），不在主页面里。首页 Q&A 入口和 Q&A 页面条目不完整且只有一条展开。提取脚本必须从全量展开状态画板提取，结合 5 个分类展开页交叉校验。
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（确认数据源位置）
  - `design-spec/source-map.json`（记录 Q&A 数据源画板位置）
- **依赖**：0.1
- **验收标准**：
  - [ ] 确认"Q&A-v2 全量展开状态"画板包含 64 条完整 Q&A
  - [ ] 确认全量展开状态在"交互状态补充画板"中，不在主页面
  - [ ] 记录 5 个分类展开页名称用于交叉校验
- **优先级**：P0

### 0.6 冻结移动端

- **描述**：冻结移动端开发，等待 Open Design 交付移动端设计稿。在此之前，禁止从桌面版推断移动端视觉。
- **涉及文件**：
  - `design-spec/source-map.json`（记录移动端状态为"冻结"）
- **依赖**：无
- **验收标准**：
  - [ ] 移动端标记为"冻结，等待 Open Design 交付"
  - [ ] 明确禁止从桌面推断移动端
- **优先级**：P0

### Phase 0 产出

- `design-spec/source-map.json`：包含前台设计源映射（含 frame 分类标记）、后台视觉源映射、已有代码处置决策、已有资产清单、Q&A 数据源位置、移动端冻结状态

### Phase 0 门控

- [ ] 所有设计源版本和位置已确认
- [ ] **所有顶层 frame 已分类标记**（page-design / component-library / standalone-component / annotation / interaction-state）
- [ ] 移动端草稿已确认删除
- [ ] 已有代码处置决策已记录
- [ ] 移动端已冻结
- [ ] source-map.json 产出并评审通过

---

## Phase 1：设计规格提取（Design Spec Extraction）

> 目标：从 .pen 设计稿逐节点提取前台所有结构化数据和视觉规格（23 字段），从 admin-prototype HTML 逐 DOM 节点提取后台 CSS 视觉参数。这是所有后续开发的数据源头。

### 1.1 .pen JSON 节点提取脚本

- **描述**：编写 Python 脚本递归遍历 `BM-Pilates-Design-v1.3.pen` 的 `children` 树，提取每个组件的完整属性（23 个字段：id/name/type/content/x/y/width/height/layoutDirection/align/justify/padding/gap/fill/stroke/radius/effect/fontFamily/fontSize/fontWeight/lineHeight/letterSpacing/opacity/children/order），按页面分组输出为结构化 JSON。参考 `code/` 目录下已有脚本的 `find_node()` 函数模式。
- **⚠️ Frame 分类过滤规则（必须实现）**：脚本不能无差别遍历所有顶层 frame，必须根据 Phase 0.1 的 source-map.json 分类标记进行过滤：
  - ✅ **提取**：标记为 `page-design` 的 frame（前台页面设计稿）
  - ✅ **提取**：标记为 `interaction-state` 的 frame 中的内容数据（Q&A 全量展开状态等，提取文本内容而非视觉规格）
  - ⚠️ **单独输出**：标记为 `component-library` 和 `standalone-component` 的 frame，输出到独立的 `design-spec/frontend/component-library.json`，供组件开发参考，不混入页面规格
  - ❌ **过滤**：标记为 `annotation` 的 frame（Flex Layout 交互注释），不纳入任何输出
  - 脚本应在遍历前读取 source-map.json，按分类标记决定每个顶层 frame 的处理方式
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（源文件）
  - `design-spec/source-map.json`（Frame 分类标记来源）
  - `code/extract_pen_nodes.py`（新建）
  - `design-spec/frontend/pen-nodes.json`（生成的页面节点数据）
  - `design-spec/frontend/component-library.json`（生成的组件库节点数据，单独输出）
- **依赖**：Phase 0（特别是 0.1 的 frame 分类标记）
- **验收标准**：
  - [ ] 脚本根据 source-map.json 分类标记过滤 frame，不无差别遍历
  - [ ] 标记为 `page-design` 的 frame 逐节点提取完整 23 字段属性集
  - [ ] 标记为 `annotation` 的 Flex Layout 交互注释被过滤，不出现在输出中
  - [ ] 组件库页面和散落组件输出到独立的 component-library.json，不混入页面规格
  - [ ] 输出 JSON 可被后续脚本直接 import 使用
  - [ ] 视觉保真验证：随机抽取 5 个组件，手测尺寸/坐标与 Penpot 设计工具打开结果一致
- **优先级**：P0

### 1.2 设计 Token -> CSS 变量同步

- **描述**：从 .pen 的 `variables` 字段提取设计 Token，与现有 `global.css` 的 CSS 自定义属性对比，修复不匹配项（特别是 --font-primary 的冲突：.pen 用 `Funnel Sans` vs 代码用 `Noto Serif SC`），统一命名层级。生成设计 Token 映射文档。所有颜色 Token 以 CSS 变量形式定义（`var(--color-xxx)`），为暗色模式预留。
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（变量来源）
  - `website/src/styles/global.css`（更新）
  - `docs/design-token-map.md`（生成）
- **依赖**：1.1
- **验收标准**：
  - [ ] `--font-primary` 的值根据设计稿确认统一（决策：使用 Noto Serif SC，与设计稿保持一致的品牌调性；.pen 中 Funnel Sans 为备选探索）
  - [ ] .pen 中存在的 admin 相关 Token（admin-accent, admin-bg 等）同步到 CSS
  - [ ] 所有字号 Token 交叉验证无遗漏
  - [ ] 所有颜色 Token 以 CSS 变量形式定义，命名规范统一
  - [ ] 视觉保真验证：页面渲染后 H1/H2/Body 字号与 .pen 设计稿像素级一致
- **优先级**：P0

### 1.3 QA 64 条完整数据提取

- **描述**：从 .pen 设计稿中的"Q&A-v2 全量展开状态"画板（位于交互状态补充画板中，不在主页面里）提取全部 64 条 QA 数据。结合 5 个分类展开页交叉校验。每条包含 question、answer（三段式：简要结论 -> 科学解释 -> 行动建议）、tags、anchor。对比当前 `src/data/qa.ts` 中 26 条数据的差异，补全缺失条目。生成内容数据 JSON。
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（源）
  - `code/extract_qa_from_pen.py`（新建）
  - `website/src/content-data/qa.json`（生成的目标文件）
- **依赖**：1.1
- **验收标准**：
  - [ ] 提取出完整 64 条 QA（非 26 条，非 57 条）
  - [ ] 每条 answer 包含明确的三段式结构标记（brief/scientific/action）
  - [ ] answer 内容与 .pen 设计稿中对应 QA 的文本内容完全一致
  - [ ] 设计稿中 5 个分类的 Tag 全部提取并归档
  - [ ] 注明全量数据在"交互状态补充画板"的全量展开状态中，不在主页面里
  - [ ] 视觉保真验证：随机 5 条 QA 的 question/answer 文本与 .pen 中对应节点的手工读取结果一致
- **优先级**：P0

### 1.4 课程数据提取

- **描述**：从 .pen 设计稿提取全部 9 条课程数据（3 体验课 + 6 正式课），包括名称、价格、时长、分类、描述、适合人群、图片路径。对比 `src/data/courses.ts` 确认一致性。生成内容数据 JSON。
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（源）
  - `website/src/content-data/courses.json`（生成）
- **依赖**：1.1
- **验收标准**：
  - [ ] 9 条课程数据完整
  - [ ] 字段与 types/index.ts 的 Course 接口一致
  - [ ] 视觉保真验证：每条课程的名称/价格与 .pen 课程卡片中文本一致
- **优先级**：P0

### 1.5 知识库文章数据提取

- **描述**：从 .pen 设计稿提取知识库列表页和详情页的文章数据，包含 slug、title、description、category、tags、coverImage、template 等。对比 `src/data/articles.ts` 和 `src/content/articles/*.md`。生成内容数据 JSON。
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（源）
  - `website/src/content-data/articles.json`（生成）
- **依赖**：1.1
- **验收标准**：
  - [ ] 文章数据完整，字段与 types 定义一致
  - [ ] 7 篇文章 coverImage 路径确认
  - [ ] 视觉保真验证：列表页/详情页标题和内容与 .pen 对应节点一致
- **优先级**：P0

### 1.6 导师/客户见证数据提取

- **描述**：从 .pen 设计稿提取导师（姓名、职称、资质、专长、个人简介、照片）和客户见证（作者、角色、内容、评分、日期）数据。生成内容数据 JSON。
- **涉及文件**：
  - `design/BM-Pilates-Design-v1.3.pen`（源）
  - `website/src/content-data/instructors.json`（生成）
  - `website/src/content-data/testimonials.json`（生成）
- **依赖**：1.1
- **验收标准**：
  - [ ] 导师和客户见证字段完整
  - [ ] 视觉保真验证：与 .pen 对应卡片节点内容一致
- **优先级**：P0

### 1.7 管理后台 HTML 提取（含 CSS 视觉参数）

- **描述**：从 `design/admin-prototype-v1/` 的 16 个 HTML 文件提取结构、交互规格和 CSS 视觉参数。
  - **结构/交互提取**：路由、导航组、CRUD 字段、交互模式（full-page-jump/right-drawer/modal/inline-expand/bottom-panel）、数据状态
  - **CSS 视觉参数提取（重大增强）**：逐 DOM 节点提取颜色/字号/间距/圆角/阴影/布局等 CSS 参数，生成 `design-spec/admin/admin-visual-spec.json`
  - 与后台分析 JSON 交叉验证
- **涉及文件**：
  - `design/admin-prototype-v1/*.html`（源）
  - `docs/后台管理系统-统一规格.md`（参考）
  - `website/src/content-data/admin-routes.json`（生成，路由配置）
  - `website/src/content-data/admin-components.json`（生成，共享组件规格）
  - `design-spec/admin/admin-visual-spec.json`（生成，CSS 视觉参数）← 新增
- **依赖**：Phase 0
- **验收标准**：
  - [ ] 16 个页面路由全部提取
  - [ ] 每个页面的字段集合、交互模式确认
  - [ ] 4 个共享组件（MediaSelector/ContentPicker/ConfirmModal/UploadModal）规格提取
  - [ ] **每个 HTML 页面的 CSS 视觉参数逐 DOM 节点提取**（颜色/字号/间距/圆角/阴影/布局等）
  - [ ] admin-visual-spec.json 产出，包含所有页面的 CSS 规格表
- **优先级**：P0

### 1.8 图片资源整理

- **描述**：将 `design/图片素材/` 中的图片按用途分类复制到 `website/public/images/` 目录，建立命名规范（`{用途}-{编号}.{ext}`），生成图片清单。标记尚未准备的占位图片。
- **涉及文件**：
  - `design/图片素材/`（源）
  - `website/public/images/`（目标）
  - `website/src/content-data/image-manifest.json`（生成）
- **依赖**：无
- **验收标准**：
  - [ ] 所有图片复制到统一目录
  - [ ] 图片清单包含路径、尺寸、用途说明
  - [ ] 缺失图片标记 placeholder
- **优先级**：P1

### Phase 1 门控：audit:design 偏差审计

- [ ] 节点覆盖率 100%：前台 5 个页面 + 8 个 section + 状态板均有节点规格
- [ ] 后台 16 个 HTML 页面均有 CSS 视觉参数规格
- [ ] Q&A 输出 64 条，无占位数据
- [ ] 抽样验证：随机抽取组件，节点规格与设计稿手工读取一致
- [ ] `npm run audit:design`（提取阶段版）通过：检查所有 design-spec 文件完整性

---

## Phase 2：前端基础设施（Frontend Infrastructure）

> 目标：搭建 Astro 项目骨架，建立类型体系、数据加载层、布局系统、CSS 变量体系和 i18n 框架。从本 Phase 起，所有颜色用 CSS 变量、所有文字用 i18n 键，为暗色模式和英文预留架构。

### 2.1 Astro 项目初始化与配置

- **描述**：检查 `website/` 现有 Astro 配置的正确性，确认 Astro 5 + Tailwind CSS 4 + @astrojs/sitemap 集成工作正常。更新 `astro.config.mjs` 加入预渲染优化、样式内联策略。更新 `tsconfig.json` 确认 `resolveJsonModule: true` 已启用。
- **涉及文件**：
  - `website/astro.config.mjs`
  - `website/tsconfig.json`
  - `website/package.json`
- **依赖**：Phase 0
- **验收标准**：
  - [ ] `astro build` 成功，dist/ 输出正确
  - [ ] Tailwind CSS 4 的 `@import "tailwindcss"` 编译正常
  - [ ] TypeScript strict 模式编译无错误
  - [ ] resolveJsonModule 启用，JSON 文件可直接 import
- **优先级**：P0

### 2.2 类型定义更新（同步 JSON 数据）

- **描述**：根据 `bm-frontend-requirements.json` 和后台分析 JSON 的数据实体定义，更新 `src/types/index.ts`。新增或完善以下类型：QAAnswer（三段式结构）、KnowledgeArticle（含 body/htmlContent）、AdminRoute、AdminNavGroup、AdminComponentSpec。确保所有类型与 JSON 数据格式一致。
- **涉及文件**：
  - `website/src/types/index.ts`（更新）
  - `bm-frontend-requirements.json`（参考）
- **依赖**：2.1
- **验收标准**：
  - [ ] QAItem.answer 支持三段式结构（brief/scientific/action）
  - [ ] KnowledgeArticle 包含完整 11 字段
  - [ ] 新增的管理后台类型与后台分析 JSON 一致
  - [ ] 所有类型在 tsc 下无错误
- **优先级**：P0

### 2.3 JSON 数据文件迁移

- **描述**：将现有 `src/data/*.ts` 的数据迁移到 `website/src/content-data/*.json`。`website/src/content-data/` 下包含：qa.json, courses.json, articles.json, instructors.json, testimonials.json, site-config.json, admin-routes.json, admin-components.json, image-manifest.json。更新所有页面 import 路径从 `src/data/*.ts` 改为 `../../content-data/*.json`。保留 `.ts` 文件作为迁移过渡，Phase 2 完成后清理。数据存储位置在 Astro 项目内，更符合约定。
- **涉及文件**：
  - `website/src/content-data/*.json`（Phase 1 生成的文件）
  - `website/src/data/*.ts`（保留过渡，逐步依赖减少）
  - `website/src/pages/*.astro`（更新 import）
  - `website/src/components/**/*.astro`（更新 import）
- **依赖**：2.2
- **验收标准**：
  - [ ] 所有页面从 JSON 文件导入数据，`astro build` 成功
  - [ ] 数据类型与 TypeScript 类型匹配，无运行时错误
  - [ ] 数据内容与 Phase 1 提取的设计稿数据一致
  - [ ] import 路径从 `../../data/*.json` 改为 `../../content-data/*.json`
- **优先级**：P0

### 2.4 布局系统完善

- **描述**：检查并完善 `BaseLayout.astro` 和 `PageLayout.astro`。BaseLayout 负责：HTML 结构、字体加载（Noto Serif SC / Inter / Geist）、全局 CSS、SEO meta、SchemaOrg 基础注入、语言属性。PageLayout 负责：Navbar + 主内容区 + Footer 的组合、页面级元数据传递、滚动行为。
- **涉及文件**：
  - `website/src/layouts/BaseLayout.astro`（更新）
  - `website/src/layouts/PageLayout.astro`（更新）
  - `website/src/styles/global.css`（确认）
- **依赖**：2.1
- **验收标准**：
  - [ ] 字体预加载（<link rel="preload">）配置正确
  - [ ] SEO meta 标签（title/description/og/canonical）通过 Astro 的 `Astro.props` 传递
  - [ ] 视觉保真验证：页面整体布局（Navbar 位置、footer 位置、内容区 max-width: 1440px）与 .pen 设计稿一致
- **优先级**：P0

### 2.5 内容集合适配迁移

- **描述**：将 `src/content/articles/*.md` 知识库文章迁移为 JSON 数据格式（body 字段存储 HTML/markdown 内容）。更新 `src/content.config.ts` 或改为纯 JSON 加载。确认 Zod schema 与 types 一致。
- **涉及文件**：
  - `website/src/content.config.ts`（更新或废弃）
  - `website/src/content/articles/*.md`（迁移）
  - `website/src/content-data/articles.json`（补充 body 字段）
  - `website/src/pages/knowledge/[slug].astro`（更新加载逻辑）
- **依赖**：2.3
- **验收标准**：
  - [ ] 知识库详情页从 JSON 加载文章内容
  - [ ] markdown 渲染正常（使用 markdown-it）
- **优先级**：P1

### 2.6 CSS 变量体系建立（暗色模式架构预留）

- **描述**：建立完整的 CSS 变量体系。所有颜色用 `var(--color-xxx)` 引用，在 `:root` 下定义亮色色值。预留 `[data-theme="dark"]` 选择器（本 Phase 不填充暗色色值，仅建立架构）。确保 global.css 中所有颜色均通过 CSS 变量引用，不直接写死色值。
- **涉及文件**：
  - `website/src/styles/global.css`（更新）
  - `website/src/styles/tokens.css`（新建，存放 CSS 变量定义）
- **依赖**：1.2
- **验收标准**：
  - [ ] 所有颜色通过 CSS 变量引用，无硬编码色值
  - [ ] `:root` 下定义完整的亮色 Token 体系
  - [ ] `[data-theme="dark"]` 选择器存在但为空（Phase 7 填充）
  - [ ] 验证：全局搜索 CSS 文件，无 `#xxx` 或 `rgb()` 硬编码颜色
- **优先级**：P0

### 2.7 i18n 框架建立（双语架构预留）

- **描述**：建立 i18n 基础框架。所有文字用 `t('key')` 引用。建立 `website/src/i18n/zh.json`（完整中文翻译）和 `website/src/i18n/en.json`（占位，本 Phase 不填充英文翻译）。在 BaseLayout 中注入 i18n 上下文。确保所有页面文字均通过 i18n 键引用。
- **涉及文件**：
  - `website/src/i18n/zh.json`（新建，完整中文）
  - `website/src/i18n/en.json`（新建，占位）
  - `website/src/i18n/index.ts`（新建，i18n 上下文逻辑）
  - `website/src/layouts/BaseLayout.astro`（注入 i18n 上下文）
  - `website/src/content-data/site-config.json`（补充语言配置）
- **依赖**：2.4
- **验收标准**：
  - [ ] 所有页面文字通过 `t('key')` 引用，无硬编码中文（内容数据除外）
  - [ ] zh.json 包含完整中文翻译键值对
  - [ ] en.json 结构与 zh.json 一致，值为占位
  - [ ] 验证：全局搜索 .astro 文件，UI 文字无硬编码中文
- **优先级**：P0

---

## Phase 3：前台通用组件（逐节点从 .pen 提取）

> 目标：所有组件严格按 .pen 设计稿的节点属性（23 字段）实现，每个视觉参数可追溯到设计稿节点规格，完成视觉保真验证后再进入 Phase 4。

### 3.1 Navbar（导航栏）

- **描述**：从 .pen 的 "首页" 页面中提取 Navbar 节点规格。实现固定顶部导航栏，透明背景+玻璃态（`background: #f5f3ed1a`，40px 圆角）。包含：品牌 Logo、导航链接（课程/导师/客户见证/Q&A/知识库）、右侧操作区（语言切换/主题切换/联系我们按钮）。注意设计稿中有两个 Navbar 实例（主题色差异），选择正确的作为标准。
- **涉及文件**：
  - `website/src/components/Navbar.astro`（重写）
  - `design-spec/frontend/pen-nodes.json`（参考节点数据）
- **依赖**：2.4
- **验收标准**：
  - [ ] 导航链接从 site-config.json 渲染
  - [ ] 滚动时背景透明度变化（JS 交互）
  - [ ] "联系我们"按钮样式（随 State 变化）
  - [ ] 语言切换/主题切换为占位按钮（交互在 Phase 7 实现）
  - [ ] 视觉保真验证：Navbar 高度/链接间距/字体大小/圆角/颜色与 .pen 对应节点完全一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.2 Footer（页脚）

- **描述**：从 .pen 设计稿提取 Footer 节点规格。实现完整页脚：联系方式（电话/微信/地址/地铁）、导航链接列、社交媒体图标、版权信息、ICP 备案号。
- **涉及文件**：
  - `website/src/components/Footer.astro`（重写）
  - `website/src/content-data/site-config.json`（联系方式/社交链接）
- **依赖**：2.4
- **验收标准**：
  - [ ] 联系方式四项全部显示
  - [ ] 社交媒体图标使用 SVG（从 .pen 提取图标路径）
  - [ ] ICP 备案号占位（后续 Phase 6 填入实际号）
  - [ ] 视觉保真验证：Footer 高度/列宽/字体/间距与 .pen 对应节点一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.3 CourseCard（课程卡片）

- **描述**：从 .pen 提取课程卡片节点规格。实现两种实例：体验课卡片（3 张）和正式课卡片（6 张）。包含：图片区（+ FloatTag 标签）、标题、价格（折后价 + 原价划线）、时长、适合人群 tag。hover 状态（图片缩放效果 + 阴影变化）。
- **涉及文件**：
  - `website/src/components/CourseCard.astro`（重写）
  - `website/src/components/FloatTag.astro`（参考或重写）
  - `website/src/content-data/courses.json`（数据）
- **依赖**：2.3
- **验收标准**：
  - [ ] 体验课和正式课卡片共用同一组件，通过 prop 区分
  - [ ] 价格显示折后价 + 原价划线
  - [ ] hover 动效与 .pen 设计的交互态一致
  - [ ] 视觉保真验证：卡片宽高/图片比例/标题字号/价格字号/圆角与 .pen 对应节点一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.4 BlogCard（知识库文章卡片）

- **描述**：从 .pen 提取知识库文章列表卡片节点规格。包含：封面图片、分类标签、标题、摘要、日期、阅读时间。支持两种 template（tutorial/column）的展示差异。
- **涉及文件**：
  - `website/src/components/BlogCard.astro`（重写）
  - `website/src/content-data/articles.json`（数据）
- **依赖**：2.3
- **验收标准**：
  - [ ] 两种 template 渲染不同布局
  - [ ] 视觉保真验证：卡片尺寸/字号/间距/圆角与 .pen 对应节点一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.5 TestimonialCard（客户见证卡片）

- **描述**：从 .pen 提取客户见证卡片节点规格。包含：头像、作者名、角色、评分星级、引用内容。支持列表布局和轮播布局。
- **涉及文件**：
  - `website/src/components/TestimonialCard.astro`（重写）
  - `website/src/content-data/testimonials.json`（数据）
- **依赖**：2.3
- **验收标准**：
  - [ ] 评分星级用 SVG 渲染
  - [ ] 视觉保真验证：卡片尺寸/引用字体大小/间距/圆角与 .pen 一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.6 TagChip（标签芯片）

- **描述**：从 .pen 提取 TagChip 节点规格。实现标签芯片组件，支持 selected/unselected/hover 三种状态。用于 QA 筛选标签、课程类型标签。
- **涉及文件**：
  - `website/src/components/TagChip.astro`（重写）
  - `website/src/content-data/qa.json`（参考标签数据）
- **依赖**：2.2
- **验收标准**：
  - [ ] 三种状态视觉差异清晰
  - [ ] 选中状态与 .pen 的 active 设计一致
  - [ ] 视觉保真验证：标签高度/内边距/字号/圆角/颜色与 .pen 对应节点一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.7 CTA（行动号召按钮）

- **描述**：从 .pen 提取 CTA 按钮节点规格。实现主按钮（primary）和次按钮（outline）两种变体，包含 hover 和 active 状态动效。
- **涉及文件**：
  - `website/src/components/CTA.astro`（重写）
- **依赖**：2.2
- **验收标准**：
  - [ ] 主按钮背景色使用 `var(--primary)`，次按钮使用 `border + transparent`
  - [ ] 视觉保真验证：按钮尺寸/内边距/圆角/字号/字重与 .pen 对应节点一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P0

### 3.8 Pagination（分页器）

- **描述**：从 .pen 提取分页器节点规格。实现分页组件，支持：页号显示、上一页/下一页、省略号（超过 5 页时）、每页条数选择器（10/15/20/30）。用于 QA 列表和知识库列表。
- **涉及文件**：
  - `website/src/components/Pagination.astro`（重写）
  - `website/src/components/Pagination.css`（新建或内联）
- **依赖**：2.2
- **验收标准**：
  - [ ] 当前页高亮、禁用态（第一/最后一页）
  - [ ] 每页条数下拉选项可用
  - [ ] 视觉保真验证：分页器尺寸/间距/字号与 .pen 对应节点一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P1

### 3.9 SchemaOrg（结构化数据注入）

- **描述**：从设计稿和前端需求确认 5 种 Schema 类型（FAQPage/Article/Course/Organization/BreadcrumbList）的实现方案。SchemaOrg.astro 负责注入 JSON-LD 脚本。
- **涉及文件**：
  - `website/src/components/SchemaOrg.astro`（重写）
  - `website/src/content-data/site-config.json`（组织信息）
- **依赖**：2.2
- **验收标准**：
  - [ ] Organization Schema 全局注入
  - [ ] FAQPage Schema 在 QA 页面注入（64 条 QA 全部包含）
  - [ ] Course Schema 在课程页面注入
  - [ ] Article Schema 在知识库详情页注入
  - [ ] BreadcrumbList 在所有页面注入
- **优先级**：P1

### 3.10 SectionLabel（板块标签）

- **描述**：从 .pen 提取 SectionLabel 节点规格。用于首页各板块的小标题标记（如 "课程体系"、"导师团队"等），含装饰性元素。
- **涉及文件**：
  - `website/src/components/SectionLabel.astro`（重写）
- **依赖**：2.2
- **验收标准**：
  - [ ] 视觉保真验证：标签尺寸/装饰线/字体与 .pen 一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P1

### 3.11 FloatTag（浮动标签）

- **描述**：从 .pen 提取 FloatTag 节点规格。用于 Hero 区域半透明悬浮标签和课程卡片的标签。带背景模糊效果和微动效。
- **涉及文件**：
  - `website/src/components/FloatTag.astro`（重写）
- **依赖**：2.2
- **验收标准**：
  - [ ] 玻璃态背景效果（backdrop-filter: blur）
  - [ ] 视觉保真验证：标签尺寸/圆角/透明度/字号与 .pen 一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P1

### 3.12 HintTrigger（提示触发器）

- **描述**：从 .pen 提取 HintTrigger 节点规格。用于 QA 页面的 "(?)" 悬停提示图标，hover 时显示提示气泡。
- **涉及文件**：
  - `website/src/components/HintTrigger.astro`（重写）
- **依赖**：2.2
- **验收标准**：
  - [ ] 悬停显示气泡提示
  - [ ] 视觉保真验证：图标尺寸/颜色/气泡样式与 .pen 一致
  - [ ] **每个视觉参数可追溯到 .pen 节点规格**
- **优先级**：P1

### 3.13 ScrollReveal（滚动出现动画）

- **描述**：实现 IntersectionObserver 驱动的滚动出现动画组件。从 .pen 确认各板块的动画方向（fade-in-up、fade-in-left、fade-in-right）。包装任意子组件。
- **涉及文件**：
  - `website/src/components/home/ScrollReveal.astro`（重写）
- **依赖**：无
- **验收标准**：
  - [ ] 元素进入 viewport 后触发动效
  - [ ] 支持多种动画方向
  - [ ] 不影响页面布局（`opacity: 0` 初始状态）
- **优先级**：P1

### Phase 3 门控：audit:design 偏差审计

- [ ] 每个组件都有对应 design-spec 来源
- [ ] 每个视觉参数可追溯到节点规格
- [ ] 浏览器截图与设计稿截图做像素/布局偏差审计
- [ ] `npm run audit:design` 通过：组件渲染 vs 节点规格偏差 < 阈值

---

## Phase 4：前台页面（Frontend Pages）

> 目标：实现全部 4 个前端页面，所有数据来自 JSON，所有组件已验证视觉保真。

### 4.1 首页（Home Page）— 9 个板块

- **描述**：组合 9 个 section 组件构建首页。每个 section 从 .pen 对应页面提取规格。
  - Navbar（Phase 3.1）
  - HeroSection：左文右图布局，左侧 560px 文案区（tagline + H1 80px + subtitle 495px + 双 CTA + 社交证明），右侧 5 个 FloatTag 漂浮在照片区
  - PhilosophySection（品牌宣言）：全出血深色区，品牌理念文案
  - CoursesSection：精选课程展示，3 体验课 + 6 正式课
  - InstructorsSection：导师团队列表
  - TestimonialsSection：客户见证轮播
  - CultureSection（文化影响力）
  - QASection：5 个 Tab 精选入口 + 16 条精选 QA
  - KnowledgeSection（知识库入口）：最新文章卡片
  - Footer（Phase 3.2）
- **涉及文件**：
  - `website/src/pages/index.astro`（重写）
  - `website/src/components/home/HeroSection.astro`（重写）
  - `website/src/components/home/PhilosophySection.astro`（重写）
  - `website/src/components/home/CoursesSection.astro`（重写）
  - `website/src/components/home/InstructorsSection.astro`（重写）
  - `website/src/components/home/TestimonialsSection.astro`（重写）
  - `website/src/components/home/CultureSection.astro`（重写）
  - `website/src/components/home/QASection.astro`（重写）
  - `website/src/components/home/KnowledgeSection.astro`（重写）
  - `website/src/content-data/site-config.json`, `courses.json`, `instructors.json`, `testimonials.json`, `qa.json`, `articles.json`（数据）
- **依赖**：Phase 3 全部完成
- **验收标准**：
  - [ ] 9 个板块完整渲染，数据正确
  - [ ] Hero 区域 5 个 FloatTag 位置与 .pen 一致
  - [ ] QA Tab 切换交互正常（5 个 Tab 切换精选问题）
  - [ ] 品牌宣言区全出血深色背景正确
  - [ ] 页面加载性能（Lighthouse）：LCP < 2.5s，所有图片 lazy-load
  - [ ] 视觉保真验证：每个板块的布局/尺寸/间距/颜色/字体与 .pen 对应页面节点完全一致（逐板块截图对比）
- **优先级**：P0

### 4.2 课程体系页面（Courses Page）

- **描述**：实现课程列表页面。Tab 切换（体验课/正式课），课程卡片网格布局，课程详情展开（右侧抽屉或内联展开）。包含 SectionLabel 和 CTA 组件。
- **涉及文件**：
  - `website/src/pages/courses.astro`（重写）
  - `website/src/content-data/courses.json`（数据）
- **依赖**：3.3, 3.6, 3.7, 3.10
- **验收标准**：
  - [ ] Tab 切换流畅，体验课 3 卡 / 正式课 6 卡
  - [ ] 视觉保真验证：页面整体布局/Tab 样式/卡片网格与 .pen 课程页面节点一致
- **优先级**：P1

### 4.3 Q&A 问答专区页面（QA Page）

- **描述**：实现完整 QA 页面。包含：搜索框（fuse.js 即时过滤）、Tag 标签栏（多选交集筛选 + 悬停提示）、手风琴列表（展开/收起、transition 动画）、空状态（无结果时显示）、分页器（10/15/20/30）、"我要提问"提交表单（昵称+问题，无注册）。
  - 64 条 QA 数据，三段式回答渲染
  - 搜索 + Tag 多选交集过滤（搜索词模糊匹配 + Tag 精确匹配）
  - Sticky 搜索+Tag 栏（滚动时固定顶部）
  - ? icon 悬停提示搜索技巧
- **涉及文件**：
  - `website/src/pages/qa.astro`（重写）
  - `website/src/content-data/qa.json`（数据）
  - `website/src/components/Pagination.astro`（使用）
  - `website/src/components/TagChip.astro`（使用）
  - `website/src/components/HintTrigger.astro`（使用）
- **依赖**：3.6, 3.8, 3.12
- **验收标准**：
  - [ ] 64 条 QA 全部显示，分段正确（brief -> scientific -> action）
  - [ ] 搜索实时过滤（无延迟 > 300ms）
  - [ ] 多 Tag 交集选择正确
  - [ ] 分页正确（每页 N 条，总计页数计算正确）
  - [ ] 空状态显示设计稿样式
  - [ ] 提交表单：昵称+问题必填验证，提交成功提示
  - [ ] 手风琴展开/收起动画流畅
  - [ ] Sticky bar 滚动时固定正确
  - [ ] Schema FAQPage 标记包含所有 64 条 QA
  - [ ] 视觉保真验证：每个 UI 状态（搜索态/筛选态/展开态/空态）与 .pen 对应页面节点一致
- **优先级**：P0

### 4.4 知识库列表页（Knowledge List Page）

- **描述**：实现知识库文章列表。展示文章卡片网格，按日期倒序排列。包含分类筛选、搜索功能。
- **涉及文件**：
  - `website/src/pages/knowledge/index.astro`（重写）
  - `website/src/content-data/articles.json`（数据）
  - `website/src/components/BlogCard.astro`（使用）
- **依赖**：3.4
- **验收标准**：
  - [ ] 文章列表按日期倒序
  - [ ] 支持分类筛选
  - [ ] 视觉保真验证：列表布局/卡片样式与 .pen 知识库列表页一致
- **优先级**：P1

### 4.5 知识库详情页（Knowledge Detail Page）

- **描述**：实现文章详情页。包含：封面图片、标题/作者信息、目录导航（TOC）、正文渲染（markdown-it -> HTML）、相关文章推荐、上下篇文章导航。支持 tutorial 和 column 两种模板。
- **涉及文件**：
  - `website/src/pages/knowledge/[slug].astro`（重写）
  - `website/src/content-data/articles.json`（数据）
  - `website/src/components/BlogCard.astro`（使用）
- **依赖**：3.4
- **验收标准**：
  - [ ] markdown-it 渲染正常，代码块/引用/列表等元素有样式
  - [ ] TOC 目录导航正确
  - [ ] 两种模板渲染不同布局
  - [ ] Article Schema 注入
  - [ ] 视觉保真验证：详情页布局/排版/间距与 .pen 对应详情页节点一致
- **优先级**：P1

### 4.6 暗色模式架构验证

- **描述**：验证 Phase 2.6 建立的 CSS 变量体系是否覆盖所有颜色使用点。**不填充暗色色值**（暗色色值在 Phase 7 填充），仅验证架构完整性。检查所有组件和页面是否都通过 CSS 变量引用颜色，无硬编码色值遗漏。
- **涉及文件**：
  - `website/src/styles/global.css`（检查）
  - `website/src/styles/tokens.css`（检查）
  - `website/src/components/**/*.astro`（检查）
  - `website/src/pages/*.astro`（检查）
- **依赖**：4.1
- **验收标准**：
  - [ ] 全局搜索所有 CSS/astro 文件，无硬编码色值（`#xxx`、`rgb()`、`rgba()`）
  - [ ] 所有颜色均通过 `var(--color-xxx)` 引用
  - [ ] `[data-theme="dark"]` 选择器存在且结构完整（值留空）
  - [ ] 验证报告：列出所有颜色使用点，确认 100% 覆盖
- **优先级**：P1（架构验证，非功能实现）

### 4.7 双语框架架构验证

- **描述**：验证 Phase 2.7 建立的 i18n 键是否覆盖所有 UI 文字。**不填充英文翻译**（英文翻译在 Phase 7 填充），仅验证架构完整性。检查所有页面和组件是否都通过 `t('key')` 引用 UI 文字，无硬编码中文遗漏（内容数据如 Q&A/课程/文章除外）。
- **涉及文件**：
  - `website/src/i18n/zh.json`（检查）
  - `website/src/i18n/en.json`（检查）
  - `website/src/components/**/*.astro`（检查）
  - `website/src/pages/*.astro`（检查）
- **依赖**：4.1
- **验收标准**：
  - [ ] 全局搜索所有 .astro 文件，UI 文字无硬编码中文（内容数据除外）
  - [ ] 所有 UI 文字均通过 `t('key')` 引用
  - [ ] zh.json 包含完整中文翻译键值对
  - [ ] en.json 结构与 zh.json 一致（值为占位）
  - [ ] 验证报告：列出所有 i18n 键使用点，确认 100% 覆盖
- **优先级**：P1（架构验证，非功能实现）

### 4.8 404 页面

- **描述**：实现 404 错误页面，包含品牌视觉元素和返回首页链接。
- **涉及文件**：
  - `website/src/pages/404.astro`（重写）
- **依赖**：2.4
- **验收标准**：
  - [ ] 视觉保真验证：与 .pen 404 设计一致
- **优先级**：P1

---

## Phase 5：管理后台 v1（Admin Panel）

> 目标：实现 16 个后台管理页面（v1 范围），使用 Astro SSR + Cookie Session + JSON 文件持久化。无数据库，无 React，无额外运行时依赖。所有后台视觉参数从 admin-prototype-v1 HTML 提取，与原型逐 DOM 节点对照。

### 5.1 管理后台框架（Layout/Sidebar/TopBar/DataTable/Form）

- **描述**：实现后台管理的基础框架组件。
  - AdminLayout：左侧 Sidebar（8 个导航组，可折叠）+ 顶部 TopBar（用户信息/退出）+ 主内容区
  - DataTable：响应式表格组件，支持排序/分页/搜索/批量选择（v1 基础版，v2 增强批量操作）
  - FormField：表单字段组件，支持 input/textarea/select/image-picker/tag-input 等类型
  - ConfirmModal：删除确认/发布确认弹窗
  - LoadingState / EmptyState / ErrorState：三种数据状态展示组件
- **涉及文件**：
  - `website/src/admin/layouts/AdminLayout.astro`（新建）
  - `website/src/admin/components/Sidebar.astro`（新建）
  - `website/src/admin/components/TopBar.astro`（新建）
  - `website/src/admin/components/DataTable.astro`（新建）
  - `website/src/admin/components/FormField.astro`（新建）
  - `website/src/admin/components/ConfirmModal.astro`（新建）
  - `website/src/admin/components/StateDisplay.astro`（新建）
  - `website/src/admin/styles/admin.css`（新建）
  - `website/src/content-data/admin-routes.json`（导航数据）
  - `website/src/content-data/admin-components.json`（组件规格）
  - `design-spec/admin/admin-visual-spec.json`（CSS 视觉参数）← 新增参考
- **依赖**：2.3, 2.4
- **验收标准**：
  - [ ] Sidebar 8 个导航组渲染正确，可折叠组展开/收起正常
  - [ ] 当前页面在 Sidebar 中高亮
  - [ ] DataTable 支持：排序（点击表头）、分页（10/20/50 条/页）、搜索（模糊匹配）
  - [ ] 三种数据状态（loading/empty/error）显示正确
  - [ ] **视觉保真验证：Layout 布局/Sidebar 宽度/颜色与 admin-prototype-v1 HTML 逐 DOM 节点对照一致**（明确以 admin-prototype-v1/*.html 为唯一视觉源，不使用 .pen 后台 frame）
- **优先级**：P1

### 5.2 管理员认证（Login + Cookie Session）

- **描述**：实现管理员登录页面和会话管理。
  - Login Page：用户名+密码表单，记住密码选项
  - Session 管理：使用 `crypto.randomUUID` 生成 session token，服务端内存存储或加密 Cookie
  - 中间件：受保护路由重定向到 /admin/login
  - 密码验证：硬编码管理员凭据（1-3 个管理员，未来可扩展）
- **涉及文件**：
  - `website/src/pages/admin/login.astro`（新建）
  - `website/src/middleware.ts`（新建）
  - `website/src/admin/auth.ts`（新建）
  - `website/src/content-data/admin-routes.json`（补充登录路由配置）
- **依赖**：5.1
- **验收标准**：
  - [ ] 未登录访问 /admin/* 重定向到 /admin/login
  - [ ] 登录成功后跳转到 /admin/dashboard
  - [ ] Session 过期自动退出
  - [ ] **视觉保真验证：登录页与 admin-prototype-v1 HTML 逐 DOM 节点对照一致**
- **优先级**：P1

### 5.3 Dashboard（总览页）

- **描述**：实现管理后台 Dashboard。显示关键数据概览：课程总数、QA 总数、知识库文章数、待审核 QA 数、最近更新内容列表。
- **涉及文件**：
  - `website/src/pages/admin/dashboard.astro`（新建）
  - `website/src/content-data/courses.json`, `qa.json`, `articles.json`（统计数据）
- **依赖**：5.2
- **验收标准**：
  - [ ] 4 个关键指标卡片显示正确数字
  - [ ] 最近更新列表按日期排序
  - [ ] **视觉保真验证：与 admin-prototype-v1 HTML 逐 DOM 节点对照一致**
- **优先级**：P1

### 5.4 课程管理 CRUD（Courses）

- **描述**：实现课程的增删改查。18 个字段，使用 full-page-jump 交互模式（新建/编辑跳转独立页面）。DataTable 列表页 + 编辑表单页。
  - 列表页：排序、搜索、翻页
  - 编辑页：18 字段表单（含图片选择器、适合人群多选 Tag）
  - 删除确认弹窗
  - 字段校验（价格正数、时长正整数等）
  - v2 推迟：拖拽排序、批量操作
- **涉及文件**：
  - `website/src/pages/admin/content/courses.astro`（新建，列表）
  - `website/src/pages/admin/content/courses/[id].astro`（新建，编辑）
  - `website/src/admin/components/forms/CourseForm.astro`（新建）
  - `website/src/content-data/courses.json`（目标文件）
  - `website/src/admin/api/save.ts`（新建，POST 保存端点）
- **依赖**：5.2, 5.3, 5.11（媒体库 MediaSelector 依赖）
- **验收标准**：
  - [ ] 列表页：排序/搜索/翻页正常
  - [ ] 新增课程：表单提交 -> JSON 文件写入 -> 列表页刷新可见
  - [ ] 编辑课程：预填数据 -> 修改保存 -> 列表页更新
  - [ ] 删除课程：确认弹窗 -> 删除 -> 列表页更新
  - [ ] 图片选择器调用 MediaSelector 组件
  - [ ] 表单校验提示清晰
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P1

### 5.5 Q&A 管理 CRUD

- **描述**：实现问答的增删改查。11 个字段，使用 full-page-jump 交互模式。包含三段式回答编辑（brief/scientific/action 三个字段）。支持多 Tag 选择。
  - v2 推迟：批量操作
- **涉及文件**：
  - `website/src/pages/admin/content/qa.astro`（新建，列表）
  - `website/src/pages/admin/content/qa/[id].astro`（新建，编辑）
  - `website/src/admin/components/forms/QAForm.astro`（新建）
  - `website/src/content-data/qa.json`（目标文件）
- **依赖**：5.2
- **验收标准**：
  - [ ] 64 条 QA 完整加载
  - [ ] 三段式分别编辑
  - [ ] 新增/编辑/删除功能完整
  - [ ] 三条补充验证：必填字段校验、超长文本截断、Tag 选择联动
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P1

### 5.6 知识库管理 CRUD

- **描述**：实现知识库文章的增删改查。13 个字段，使用 full-page-jump 交互模式。包含 markdown 编辑（使用原生 textarea 而非富文本编辑器，简单 markdown 语法提示）。
  - v2 推迟：批量操作、相关文章/Q&A 选择器
- **涉及文件**：
  - `website/src/pages/admin/content/knowledge.astro`（新建，列表）
  - `website/src/pages/admin/content/knowledge/[id].astro`（新建，编辑）
  - `website/src/admin/components/forms/ArticleForm.astro`（新建）
  - `website/src/content-data/articles.json`（目标文件）
- **依赖**：5.2
- **验收标准**：
  - [ ] 文章列表显示全部 7 篇文章
  - [ ] Markdown 编辑 -> 保存 -> 前端详情页显示正确
  - [ ] template 切换（tutorial/column）
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P1

### 5.7 导师管理 CRUD

- **描述**：实现导师的增删改查。9 个字段，使用 right-drawer 交互模式（编辑在右侧抽屉中完成）。
- **涉及文件**：
  - `website/src/pages/admin/content/instructors.astro`（新建，列表+抽屉编辑）
  - `website/src/admin/components/forms/InstructorForm.astro`（新建）
  - `website/src/admin/components/RightDrawer.astro`（新建）
  - `website/src/content-data/instructors.json`（目标文件）
- **依赖**：5.2, 5.11（媒体库 MediaSelector 依赖）
- **验收标准**：
  - [ ] 右侧抽屉正确打开/关闭
  - [ ] 9 字段表单完整
  - [ ] CRUD 功能完整
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P1

### 5.8 客户见证管理 CRUD

- **描述**：实现客户见证的增删改查。5 个字段，使用 modal 交互模式（编辑在弹窗中完成）。
- **涉及文件**：
  - `website/src/pages/admin/content/testimonials.astro`（新建，列表+modal 编辑）
  - `website/src/admin/components/forms/TestimonialForm.astro`（新建）
  - `website/src/content-data/testimonials.json`（目标文件）
- **依赖**：5.2
- **验收标准**：
  - [ ] Modal 打开/关闭/数据传入正确
  - [ ] CRUD 功能完整
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.9 首页配置（Homepage Config）

- **描述**：实现首页各板块的可视化配置。板块顺序调整（v1 固定顺序，v2 拖拽排序）、板块内容选择（精选课程/导师/QA/文章的 ID 选择器）。
- **涉及文件**：
  - `website/src/pages/admin/pages/homepage.astro`（新建）
  - `website/src/content-data/site-config.json`（扩展首页配置字段）
- **依赖**：5.2
- **验收标准**：
  - [ ] 各板块内容选择器可用
  - [ ] 保存后首页显示对应数据
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.10 导航与页脚配置（Navigation Config）

- **描述**：实现导航链接和页脚内容的配置。导航项顺序（v1 固定，v2 拖拽排序）、联系方式编辑。
- **涉及文件**：
  - `website/src/pages/admin/pages/navigation.astro`（新建）
  - `website/src/content-data/site-config.json`（导航/联系方式配置）
- **依赖**：5.2
- **验收标准**：
  - [ ] 导航链接添加/删除/编辑
  - [ ] 联系方式更新
  - [ ] 保存后前端 Navbar/Footer 更新
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.11 媒体库（Media Library）

- **描述**：实现媒体文件管理。上传（UploadModal）、图片预览 Grid、文件选择器（MediaSelector 共享组件，被其他页面调用）。v1 基础上传+列表，v2 推迟：归档+30 天回收站。
  - **注意：媒体库优先级从 P2 提升为 P1**，因为课程管理（5.4）和导师管理（5.7）依赖媒体库的 MediaSelector 组件，存在依赖倒置。媒体库应在核心 CRUD 之前或同时完成。
- **涉及文件**：
  - `website/src/pages/admin/media.astro`（新建）
  - `website/src/admin/components/MediaSelector.astro`（新建，L3 模态框）
  - `website/src/admin/components/UploadModal.astro`（新建，L4 上传弹窗）
  - `website/src/content-data/image-manifest.json`（图片清单）
- **依赖**：5.2
- **验收标准**：
  - [ ] 图片上传功能正常
  - [ ] Grid 预览展示所有已上传图片
  - [ ] MediaSelector 可在其他 CRUD 页面正确弹窗
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P1（从 P2 提升，修正依赖倒置）

### 5.12 Q&A 审核中心（QA Review）

- **描述**：实现待审核 QA 列表。QA 状态管理（待审核/已通过/已拒绝），审核详情使用 right-drawer 展示。包含批量通过/拒绝。
  - 翻译审核（Translations Review）推迟到 v2
- **涉及文件**：
  - `website/src/pages/admin/review/qa.astro`（新建）
  - `website/src/content-data/qa.json`（扩展审核状态字段）
- **依赖**：5.2, 5.5
- **验收标准**：
  - [ ] QA 状态筛选（待审核/通过/拒绝）
  - [ ] 审核操作更新 JSON
  - [ ] 审核统计在 Dashboard 中更新
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.13 发布中心（Publish Center）

- **描述**：实现内容发布管理。显示待发布变更列表，一键发布（执行 astro build），发布历史记录。v1 为手动触发构建，v2 完善回滚机制。
- **涉及文件**：
  - `website/src/pages/admin/publish.astro`（新建）
  - `website/src/admin/api/build.ts`（新建，触发构建脚本）
  - `website/src/content-data/admin-components.json`（补充发布记录字段）
- **依赖**：5.2
- **验收标准**：
  - [ ] 待发布变更列表显示
  - [ ] 发布按钮触发构建脚本
  - [ ] 发布历史显示
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.14 站点设置（Site Settings）

- **描述**：实现站点基础设置。站点名称、描述、联系方式、备案号等的编辑。
- **涉及文件**：
  - `website/src/pages/admin/settings/site.astro`（新建）
  - `website/src/content-data/site-config.json`（更新）
- **依赖**：5.2
- **验收标准**：
  - [ ] 所有站点配置字段可编辑
  - [ ] 保存后前端读取更新值
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.15 SEO & GEO 设置

- **描述**：实现 SEO 元数据设置。页面级 SEO 标题/描述编辑、sitemap 配置、llms.txt 编辑、Schema 类型开关。
  - v2 推迟：GEO 关键词追踪表
- **涉及文件**：
  - `website/src/pages/admin/settings/seo-geo.astro`（新建）
  - `website/src/content-data/site-config.json`（扩展 SEO 字段）
- **依赖**：5.2
- **验收标准**：
  - [ ] 页面 SEO 元数据可编辑
  - [ ] Schema 类型可开关
  - [ ] 保存后前端元数据更新
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### 5.16 版本历史（Version History）

- **描述**：实现内容变更历史记录。显示各数据文件的编辑日志，使用 bottom-panel 展示版本对比。
- **涉及文件**：
  - `website/src/pages/admin/history.astro`（新建）
  - `website/src/admin/components/VersionDiff.astro`（新建）
  - `website/src/content-data/admin-components.json`（扩展版本记录字段）
- **依赖**：5.2
- **验收标准**：
  - [ ] 编辑日志按时间倒序
  - [ ] 版本对比（diff）显示
  - [ ] 版本回滚操作可用
  - [ ] **与 admin-prototype-v1 HTML 逐 DOM 节点对照**
- **优先级**：P2

### Phase 5 门控：audit:design 偏差审计

- [ ] 每个后台页面与 admin-prototype-v1 HTML 逐 DOM 节点对照
- [ ] 每个 CRUD 覆盖加载/空/错误/保存中/保存失败/未保存离开状态
- [ ] 发布中心能基于 JSON 内容生成前台构建输入
- [ ] `npm run audit:design` 通过：后台页面 vs admin-visual-spec.json 偏差 < 阈值

---

## Phase 6：SEO/GEO + 构建部署（SEO/GEO & Build/Deploy）

> 目标：完成全站结构化数据、站点地图、AI 索引、内部链接网络，以及构建管线配置和部署准备。包含全站设计偏差审计。

### 6.1 Schema.org 结构化数据

- **描述**：完成 5 种 Schema 类型的实现和验证。
  - Organization：全局注入，包含名称/URL/联系方式/地址
  - FAQPage：QA 页面注入，包含全部 64 条 QA 的 question/answer（如超过 Google 限制则分页多个区块）
  - Course：课程页面注入单条 Course Schema
  - Article：知识库详情页注入 Article Schema
  - BreadcrumbList：所有页面注入面包屑导航
- **涉及文件**：
  - `website/src/components/SchemaOrg.astro`（更新）
  - `website/src/pages/qa.astro`（集成 FAQPage）
  - `website/src/pages/knowledge/[slug].astro`（集成 Article）
  - `website/src/pages/courses.astro`（集成 Course）
  - `website/src/layouts/BaseLayout.astro`（集成 Organization + BreadcrumbList）
- **依赖**：4.1, 4.3, 4.4, 4.5
- **验收标准**：
  - [ ] Google Rich Results 测试工具验证通过
  - [ ] FAQPage 包含全部 64 条 QA
  - [ ] 确认 5 种 Schema 完整（FAQPage/Article/Course/Organization/BreadcrumbList）
  - [ ] BreadcrumbList 层级正确
  - [ ] Organization 联系方式完整
- **优先级**：P1

### 6.2 Sitemap / Robots / llms.txt

- **描述**：生成完整的搜索引擎索引文件。
  - sitemap.xml：自动生成（@astrojs/sitemap），包含双语 URL
  - robots.txt：允许所有爬虫，指向 sitemap
  - llms.txt：AI 友好的站点概览文件（供豆包/元宝/DeepSeek/文心一言索引）
  - llms-full.txt：完整内容文本（AI 索引用）
- **涉及文件**：
  - `website/astro.config.mjs`（sitemap 配置）
  - `website/public/robots.txt`（新建）
  - `website/public/llms.txt`（新建）
  - `website/public/llms-full.txt`（新建）
- **依赖**：4.1
- **验收标准**：
  - [ ] sitemap.xml 包含所有页面 URL
  - [ ] robots.txt 语法正确
  - [ ] llms.txt 包含站点描述、导航结构、内容索引指引
  - [ ] llms-full.txt 包含各页面内容摘要
- **优先级**：P1

### 6.3 内部链接网络

- **描述**：实现 QA 与知识库的互相链接策略。QA 回答中的相关概念链接到知识库文章，知识库文章相关问答提示。Q&A 底部"相关知识库文章"推荐，知识库底部"相关问答"推荐。
- **涉及文件**：
  - `website/src/pages/qa.astro`（增加相关文章推荐）
  - `website/src/pages/knowledge/[slug].astro`（增加相关 QA 推荐）
  - `website/src/content-data/qa.json`（补充 relatedArticles 字段）
  - `website/src/content-data/articles.json`（补充 relatedQA 字段）
- **依赖**：4.3, 4.5
- **验收标准**：
  - [ ] QA 页底部显示相关知识库文章（如有）
  - [ ] 知识库详情页底部显示相关 QA（如有）
  - [ ] 链接正确，无死链
- **优先级**：P2

### 6.4 GEO 长尾词页面优化

- **描述**：针对 64 条 Q&A 覆盖的 5 类 GEO 长尾词意图进行优化。设置页面级 SEO 元数据（title/description/keywords）、H1/H2 标签优化、FAQPage Schema 的 Geo-targeted 问答增强。
- **涉及文件**：
  - `website/src/pages/qa.astro`（SEO 元数据更新）
  - `website/src/content-data/qa.json`（补充 geoKeywords 字段）
  - `website/src/components/SchemaOrg.astro`（GEO 增强）
- **依赖**：6.1
- **验收标准**：
  - [ ] 页面 title 和 meta description 包含目标关键词
  - [ ] FAQPage 结构化数据通过验证
  - [ ] 5 类 GEO 意图均有对应 QA 覆盖（64 条 Q&A）
- **优先级**：P2

### 6.5 构建管线优化

- **描述**：优化 Astro 构建配置。确认 `inlineStylesheets: 'auto'` 生效、图片优化管道、HTML 压缩、CSS 去重。添加构建后验证脚本（检查关键页面是否生成、JSON 数据完整性）。
- **涉及文件**：
  - `website/astro.config.mjs`（更新）
  - `website/scripts/verify-build.mjs`（新建）
  - `website/package.json`（扩展 build 命令）
- **依赖**：Phase 4, Phase 5 所有页面完成
- **验收标准**：
  - [ ] `astro build` 执行无错误
  - [ ] dist/ 目录包含完整 HTML 文件
  - [ ] 每个页面 HTML 大小 < 200KB（不含图片）
  - [ ] CSS 未使用代码被 tree-shaking
- **优先级**：P1

### 6.6 Nginx / CDN 配置

- **描述**：生成部署配置文档。Nginx 配置示例（静态文件服务、gzip、缓存策略、SPA 回退（如需要）），CDN（腾讯云 CDN）缓存策略，HTTPS 证书建议。
- **涉及文件**：
  - `deploy/nginx.conf`（新建）
  - `deploy/cdn-config.md`（新建）
  - `deploy/deploy-guide.md`（新建）
- **依赖**：6.5
- **验收标准**：
  - [ ] Nginx 配置语法正确
  - [ ] CDN 缓存策略合理（HTML TTL=0、静态资源 TTL=1year）
  - [ ] 部署步骤文档清晰，单 developer 可执行
- **优先级**：P2

### 6.7 CI/CD 自动化

- **描述**：配置自动化构建与部署。Git push -> 构建 -> 上传 COS -> CDN 刷新。使用 GitHub Actions 或腾讯云 CICD。
- **涉及文件**：
  - `.github/workflows/deploy.yml`（新建或保留空白）
  - `deploy/ci-pipeline.md`（新建，CI 配置文档）
- **依赖**：6.6
- **验收标准**：
  - [ ] 文档化 CI 步骤
  - [ ] pipeline 配置模板可用
- **优先级**：P3

### 6.8 综合验证测试

- **描述**：全站端到端验证。覆盖以下检查清单：
  - 所有 4 个前端页面渲染正确，数据完整
  - 所有 16 个管理后台页面功能完整
  - 数据 CRUD -> JSON 文件写入 -> 前端读取 -> 重建
  - Schema 结构化数据验证通过
  - Lighthouse 评分（Performance >= 90, Accessibility >= 90, SEO >= 95）
  - 响应式 >= 1280px 布局正确
  - 所有链接可访问，无 404
  - **全站无设计规格缺失引用**
- **涉及文件**：
  - `deploy/verification-checklist.md`（新建）
- **依赖**：Phase 1-6 全部完成
- **验收标准**：
  - [ ] 所有检查项通过
  - [ ] 发现问题记录并修复
  - [ ] 最终版本可上线
  - [ ] **全站无设计规格缺失引用**（所有组件/页面的视觉参数均有 design-spec 来源）
- **优先级**：P1

### 6.9 全站设计偏差审计（audit:design）

- **描述**：执行全站设计偏差审计。编写 `audit:design` 脚本，对比浏览器渲染结果与设计稿节点规格，生成偏差报告。
- **涉及文件**：
  - `website/scripts/audit-design.mjs`（新建）
  - `website/package.json`（添加 `audit:design` 脚本命令）
  - `design-spec/audit-reports/`（审计报告输出目录）
- **依赖**：6.5
- **验收标准**：
  - [ ] `npm run audit:design` 可执行
  - [ ] 前台所有页面/组件与 .pen 节点规格对比，偏差 < 阈值
  - [ ] 后台所有页面与 admin-visual-spec.json 对比，偏差 < 阈值
  - [ ] 偏差报告生成，列出超阈值项
  - [ ] 超阈值项修复或记录为已知偏差
- **优先级**：P1

---

## Phase 7：暗色模式与双语内容（Dark Mode & Bilingual Content）

> 目标：填充暗色色值和英文翻译，添加主题/语言切换按钮。做好了就加开关上线，做不好就不加开关，亮色/中文零风险。

### 前置条件

- Phase 1-6 全部完成
- 亮色/中文版效果已验证（Lighthouse 达标、audit:design 通过）
- Phase 4.6 暗色模式架构验证通过（CSS 变量 100% 覆盖）
- Phase 4.7 双语框架架构验证通过（i18n 键 100% 覆盖）

### 7.1 暗色模式色值填充

- **描述**：在 `[data-theme="dark"]` 选择器下填充暗色色值。参考 .pen 设计稿中的暗色模式设计（如有）。确保暗色模式下所有页面对比度/配色合理。
- **涉及文件**：
  - `website/src/styles/tokens.css`（填充暗色 Token）
  - `website/src/styles/global.css`（补充暗色模式适配）
- **依赖**：Phase 6 完成
- **验收标准**：
  - [ ] `[data-theme="dark"]` 下所有颜色 Token 填充完整
  - [ ] 暗色模式下所有页面颜色适配，无遗漏
  - [ ] 对比度符合 WCAG AA 标准
- **优先级**：P2

### 7.2 主题切换功能

- **描述**：实现暗色模式切换（3 种模式：亮色/暗色/跟随系统）。使用 CSS 自定义属性 + localStorage 持久化。Navbar 添加主题切换按钮。
- **涉及文件**：
  - `website/src/layouts/BaseLayout.astro`（注入主题切换 JS）
  - `website/src/components/Navbar.astro`（添加主题切换按钮）
  - `website/src/scripts/theme-toggle.ts`（新建）
- **依赖**：7.1
- **验收标准**：
  - [ ] 三种模式切换正确
  - [ ] 本地存储持久化
  - [ ] 页面颜色全部适配暗色模式，无遗漏
  - [ ] 视觉保真验证：暗色模式下各页面对比度/配色合理
- **优先级**：P2

### 7.3 英文翻译填充

- **描述**：填充 `en.json` 英文翻译。所有 i18n 键值对翻译完整。翻译内容通过 AI 管线 + 运营审核流程。
- **涉及文件**：
  - `website/src/i18n/en.json`（填充完整英文翻译）
- **依赖**：Phase 6 完成
- **验收标准**：
  - [ ] en.json 所有键值对翻译完整
  - [ ] 翻译内容经运营审核
  - [ ] 英文版本页面显示正确
- **优先级**：P2

### 7.4 语言切换功能

- **描述**：实现语言切换功能。首页添加语言切换按钮（中/英）。切换时页面 URL 变化（/zh/、/en/ 前缀或 query param）。
- **涉及文件**：
  - `website/src/components/Navbar.astro`（添加语言切换按钮）
  - `website/src/layouts/BaseLayout.astro`（语言路由逻辑）
  - `website/src/scripts/lang-toggle.ts`（新建）
  - `website/src/content-data/site-config.json`（语言配置）
- **依赖**：7.3
- **验收标准**：
  - [ ] 语言切换按钮可见
  - [ ] 切换时页面 URL 变化
  - [ ] 英文版本显示正确翻译内容
  - [ ] sitemap 包含双语 URL
- **优先级**：P2

### Phase 7 验收决策

- [ ] 暗色模式测试通过 → 加开关上线
- [ ] 暗色模式测试不通过 → 不加开关，亮色零风险
- [ ] 英文翻译测试通过 → 加开关上线
- [ ] 英文翻译测试不通过 → 不加开关，中文零风险

---

## Phase 8：移动端（Mobile）

> 目标：等待 Open Design 交付移动端设计稿后，逐节点提取并实现移动端视觉。禁止从桌面版推断移动端。

### 前置条件

- Open Design 移动端官网设计稿完成
- 完成移动端节点提取（同 Phase 1 流程，针对移动端设计稿）

### 8.1 移动端设计规格提取

- **描述**：从 Open Design 移动端设计稿逐节点提取 23 字段规格，生成移动端 design-spec。
- **涉及文件**：
  - 移动端设计稿（待 Open Design 交付）
  - `design-spec/mobile/pen-nodes.json`（生成）
  - `code/extract_mobile_nodes.py`（新建）
- **依赖**：Open Design 交付移动端设计稿
- **验收标准**：
  - [ ] 移动端所有页面节点规格提取完整
  - [ ] 每个视觉参数可追溯到移动端设计稿节点规格
- **优先级**：等设计稿

### 8.2 移动端页面实现

- **描述**：按移动端设计稿实现移动端视觉。**禁止从桌面版推断移动端布局，禁止简单上下堆叠。** 只复用内容数据（`website/src/content-data/*.json`）和可复用基础组件逻辑。
- **涉及文件**：
  - `website/src/pages/*.astro`（移动端适配）
  - `website/src/components/**/*.astro`（移动端适配）
  - `design-spec/mobile/pen-nodes.json`（参考）
- **依赖**：8.1
- **验收标准**：
  - [ ] 手机端截图与移动端设计稿逐页面比对
  - [ ] 不出现简单上下堆叠桌面内容的问题
  - [ ] 每个视觉参数可追溯到移动端设计稿节点规格
  - [ ] `npm run audit:design`（移动端版）通过
- **优先级**：等设计稿

---

## 阶段依赖图

```
Phase 0 (锁源与清点)
   |
   v
Phase 1 (设计规格提取)
   |
   v
Phase 2 (前端基础设施) ----+
   |                        |
   v                        v
Phase 3 (前台通用组件)   Phase 5 (管理后台 v1)
   |                        |
   v                        |
Phase 4 (前台页面) <--------+
   |
   +-------+
   |       |
   v       v
Phase 6   Phase 7
(SEO/GEO  (暗色/双语
+部署)    内容填充)
   |
   v
Phase 8 (移动端，冻结)
```

**说明**：
- Phase 0 → Phase 1 → Phase 2 为严格串行依赖
- Phase 3 和 Phase 5 可在 Phase 2 完成后并行开发
- Phase 4 依赖 Phase 3 完成
- Phase 6 依赖 Phase 4 和 Phase 5 完成
- Phase 7 依赖 Phase 6 完成（亮色/中文版已验证后才填充暗色/英文）
- Phase 8 冻结，等 Open Design 移动端设计稿交付后启动

---

## 数据流架构

```
[Admin SSR Pages] → POST /api/save → fs.writeFileSync → website/src/content-data/*.json
                                                                    ↑
[Astro Build] → import content-data/*.json → static HTML pages → CDN
```

- 管理后台编辑 -> JSON 文件 -> Git commit -> CI 自动构建 -> CDN 发布
- 无独立 API 服务，无运行时数据库
- 前台和后台共享同一套内容数据 JSON

---

## v1 vs v2 范围定义

### v1（当前计划的核心交付）

| 范围 | 包含 |
|------|------|
| 前端页面 | 首页、课程体系、Q&A（64条）、知识库（列表+详情）、404 |
| 交互 | QA 搜索/筛选/分页/手风琴、Tab 切换、滚动动画 |
| 管理后台 | 16 个页面全部基础 CRUD、登录认证、首页配置、导航配置、媒体库、Q&A审核、发布中心、站点设置、SEO 设置、版本历史 |
| SEO | 5 种 Schema（FAQPage/Article/Course/Organization/BreadcrumbList）、sitemap、robots.txt、llms.txt、内部链接 |
| 数据持久化 | JSON 文件 + fs.writeFileSync |
| 暗色模式 | 架构在 v1（CSS 变量体系从 Phase 2 建立），内容视效果决定（Phase 7 填充，做好了上线做不好不加开关） |
| 双语切换 | 架构在 v1（i18n 框架从 Phase 2 建立），内容视效果决定（Phase 7 填充，做好了上线做不好不加开关） |

### v2（推迟到后续迭代）

| 功能 | 推迟原因 |
|------|----------|
| 批量操作（全部数据表） | 非核心链路，逐个编辑可用 |
| 拖拽排序（课程/首页板块/导航项） | 纯体验提升，不影响功能 |
| 知识库内容选择器（关联QA/文章） | 可通过手动输入 ID 替代 |
| 翻译审核页（/admin/review/translations） | AI 翻译管线未完成 |
| GEO关键词追踪表 | 需要在 SEO 运营一段时间后有数据再配置 |
| 媒体库归档+回收站 | 存储量小，基础版可用 |
| 移动端视觉 | 等 Open Design 交付移动端设计稿（Phase 8） |

---

## 文件产出清单

### 项目根
```
bm-frontend-requirements.json        ← 已有
DEV-PLAN.md（融合版）                 ← 本文件
deploy/
  nginx.conf                          ← Phase 6.6
  cdn-config.md                       ← Phase 6.6
  deploy-guide.md                     ← Phase 6.6
  ci-pipeline.md                      ← Phase 6.7
  verification-checklist.md           ← Phase 6.8
```

### design-spec/（设计规格层）← 新增
```
design-spec/
  source-map.json                     ← Phase 0（锁源映射）
  frontend/
    pen-nodes.json                    ← Phase 1.1（前台页面节点数据）
    component-library.json             ← Phase 1.1（组件库节点数据，单独输出）
  admin/
    admin-visual-spec.json            ← Phase 1.7（后台 CSS 视觉参数）← 新增
  mobile/
    pen-nodes.json                    ← Phase 8.1（移动端节点数据，冻结）
  audit-reports/                      ← Phase 6.9（审计报告输出目录）
```

### website/src/content-data/（内容数据层）← 路径变更
```
content-data/
  qa.json                             ← Phase 1.3（64 条）
  courses.json                        ← Phase 1.4
  articles.json                       ← Phase 1.5
  instructors.json                    ← Phase 1.6
  testimonials.json                   ← Phase 1.6
  site-config.json                    ← Phase 1.7 补充
  admin-routes.json                   ← Phase 1.7
  admin-components.json               ← Phase 1.7
  image-manifest.json                 ← Phase 1.8
```

### website/src/（前端代码）
```
src/
  types/index.ts                      ← 更新 Phase 2.2
  styles/
    global.css                        ← 更新 Phase 1.2 / 2.6
    tokens.css                        ← 新建 Phase 2.6（CSS 变量定义）
  content.config.ts                   ← 更新/废弃 Phase 2.5
  i18n/
    zh.json                           ← 新建 Phase 2.7（完整中文）
    en.json                           ← 新建 Phase 2.7（占位）→ 填充 Phase 7.3
    index.ts                          ← 新建 Phase 2.7（i18n 上下文）
  layouts/
    BaseLayout.astro                  ← 更新 Phase 2.4
    PageLayout.astro                  ← 更新 Phase 2.4
  admin/
    layouts/AdminLayout.astro         ← Phase 5.1
    auth.ts                           ← Phase 5.2
    middleware.ts                     ← Phase 5.2
    components/
      Sidebar.astro                   ← Phase 5.1
      TopBar.astro                    ← Phase 5.1
      DataTable.astro                 ← Phase 5.1
      FormField.astro                 ← Phase 5.1
      ConfirmModal.astro              ← Phase 5.1
      RightDrawer.astro               ← Phase 5.7
      StateDisplay.astro              ← Phase 5.1
      MediaSelector.astro             ← Phase 5.11
      UploadModal.astro               ← Phase 5.11
      VersionDiff.astro               ← Phase 5.16
    api/
      save.ts                         ← Phase 5.4
      build.ts                        ← Phase 5.13
    forms/
      CourseForm.astro                ← Phase 5.4
      QAForm.astro                    ← Phase 5.5
      ArticleForm.astro               ← Phase 5.6
      InstructorForm.astro            ← Phase 5.7
      TestimonialForm.astro           ← Phase 5.8
    styles/admin.css                  ← Phase 5.1
  scripts/
    theme-toggle.ts                   ← 新建 Phase 7.2
    lang-toggle.ts                    ← 新建 Phase 7.4
  pages/
    index.astro                       ← 更新 Phase 4.1
    courses.astro                     ← 更新 Phase 4.2
    qa.astro                          ← 更新 Phase 4.3
    404.astro                         ← 更新 Phase 4.8
    knowledge/
      index.astro                     ← 更新 Phase 4.4
      [slug].astro                    ← 更新 Phase 4.5
    admin/
      login.astro                     ← Phase 5.2
      dashboard.astro                 ← Phase 5.3
      content/
        courses.astro                 ← Phase 5.4
        courses/[id].astro            ← Phase 5.4
        qa.astro                      ← Phase 5.5
        qa/[id].astro                 ← Phase 5.5
        knowledge.astro               ← Phase 5.6
        knowledge/[id].astro          ← Phase 5.6
        instructors.astro             ← Phase 5.7
        testimonials.astro            ← Phase 5.8
      pages/
        homepage.astro                ← Phase 5.9
        navigation.astro              ← Phase 5.10
      media.astro                     ← Phase 5.11
      review/
        qa.astro                      ← Phase 5.12
      publish.astro                   ← Phase 5.13
      settings/
        site.astro                    ← Phase 5.14
        seo-geo.astro                 ← Phase 5.15
      history.astro                   ← Phase 5.16
  scripts/
    verify-build.mjs                  ← 新建 Phase 6.5
    audit-design.mjs                  ← 新建 Phase 6.9
```

### code/（提取脚本）
```
code/
  extract_pen_nodes.py                ← Phase 1.1（.pen 节点提取）
  extract_qa_from_pen.py              ← Phase 1.3（Q&A 提取）
  extract_admin_html_spec.py          ← Phase 1.7（后台 HTML CSS 提取）← 新增
  extract_mobile_nodes.py             ← Phase 8.1（移动端节点提取，冻结）
```

---

## 开发顺序建议

按依赖关系推荐的开发顺序：

1. **Phase 0**（锁源与清点）→ 必须最先完成，确认所有设计源和资产处置
2. **Phase 1**（设计规格提取）→ 必须先完成，后续所有阶段依赖设计规格和 JSON 数据
3. **Phase 2**（前端基础设施）→ 必须先完成，后续阶段需要项目骨架 + CSS 变量体系 + i18n 框架
4. **Phase 3**（前台通用组件）→ Phase 4 的前置条件
5. **Phase 4.1**（首页）→ 核心交付，优先完成
6. **Phase 4.3**（QA 页面）→ 核心交付，优先完成
7. **Phase 5.1-5.3**（Admin 框架 + 登录 + Dashboard）→ 管理员必须有工具更新内容
8. **Phase 5.11**（媒体库）→ 在核心 CRUD 之前完成（修正依赖倒置）
9. **Phase 5.4-5.7**（核心 CRUD：课程/Q&A/知识库/导师）→ 管理员核心工具
10. **Phase 5.8-5.16**（剩余管理页面）→ 优先级较低的配置和工具页面
11. **Phase 4.2, 4.4, 4.5, 4.8**（剩余前台页面）→ 按需迭代
12. **Phase 6**（SEO/GEO + 构建部署）→ 前台和后台完成后
13. **Phase 7**（暗色模式与双语内容）→ 最后填充，视效果决定是否上线
14. **Phase 8**（移动端）→ 等 Open Design 交付移动端设计稿

**推荐优先路径**：Phase 0 → 1 → 2 → 3 → 4.1 (首页) → 4.3 (QA 页面) → 5.1-5.3 (Admin 框架) → 5.11 (媒体库) → 5.4-5.7 (核心 CRUD) → 剩余页面按需迭代 → 6 (SEO/部署) → 7 (暗色/双语) → 8 (移动端，等设计稿)

---

> 本文档为 BM-Pilates 官网开发的唯一执行参考。原始文档 DEV-PLAN.md（Claude Code）和 Codex-前后端开发计划与架构评估.md（Codex）均已归档至 archive/。本文档融合了两份文档的优势：以 DEV-PLAN 的 45 个细粒度任务结构为执行底稿，注入 Codex 的原则框架（开发铁律、Source of Truth 平行轨道、设计偏差审计门控），补齐了双方遗漏项（暗色模式架构、i18n 框架、后台 CSS 提取、Q&A 64 条修正、媒体库优先级修正、锁源阶段、移动端冻结）。
