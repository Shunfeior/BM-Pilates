# Admin Panel 布局规范修复报告

**时间**: 2026-06-17 16:54 | **文件**: BM-Pilates-Admin-Panel-v1.0

## 修复项目

### 1. ✅ 面包屑放入标题栏（9页）

参考 Content-QA 页面做法，将 Breadcrumb 文本移入 Top Bar frame 内部。

| 页面 | 状态 |
|------|:--:|
| Content-Knowledge (2:6) | ✅ |
| Content-Instructors (2:7) | ✅ |
| Content-Testimonials (2:8) | ✅ |
| Pages-Homepage (2:9) | ✅ |
| Pages-Navigation (2:10) | ✅ |
| Review-QA (2:12) | ✅ |
| Review-Translations (2:13) | ✅ |
| Settings-Site (2:15) | ✅ |
| Settings-SEO-GEO (2:16) | ✅ |

操作：M() 移动 Breadcrumb 进入 Top Bar + U() 调整 x=16, y=19.5, h=17 + U() Content y→56

### 2. ✅ 操作按钮移出标题栏（2页）

将 "新建/添加" 按钮从 Top Bar 移到列表上方筛选栏中，放在搜索框左侧。

| 页面 | 按钮 | 新位置 |
|------|------|--------|
| Content-Courses | Add Button | Filter Bar 内，Search 左侧 |
| Content-QA | Add Button | Tag Filters 内，Search 左侧 |

操作：M() 移动按钮到 Filter Bar，调整 Spacer 宽度腾出空间

### 3. ⚠️ 表格列对齐（部分完成）

| 页面 | 状态 | 说明 |
|------|:--:|------|
| Content-Knowledge | ✅ | Cell 布局天然对齐 |
| Content-Courses | ⚠️ | 行使用 auto-layout，需结构级改造 |
| QA Table | ⚠️ | 同上，需固定宽度 Cell |

**限制**：这些行使用 horizontal flex 布局，手动 x 位置被忽略。需将每行拆成固定宽度 Cell 容器。

## 备注

- 已完成的有 11 页修改（2× batch_edit 操作）
- 表格对齐需在 Ardot 编辑器中手动将行结构改为 Cell 式布局
