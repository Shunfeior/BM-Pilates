# BM-Pilates 项目配置

## ⚠️ 设计原则参考
涉及 .pen / .ardot 设计稿操作时，必读共享设计原则：**`~/Workspace/.claude/DESIGN-PRINCIPLES.md`**

### Codex 写入规则
- **通用经验**（跨项目可复用的 .pen 操作技巧、组件化方法论、审计标准等）→ 追加到 `~/Workspace/.claude/DESIGN-PRINCIPLES.md`
- **BM 项目专属经验**（设计系统 Token 调整、Q&A 交互决策、页面布局规则等）→ 追加到 `docs/Design-Principles.md`
- 不确定属于哪类时，默认写入通用文件，由人工审核后再归类
- 追加格式遵循 `DESIGN-PRINCIPLES.md` 内的维护协议

## 项目概述
- BM-Pilates 官网设计与开发项目
- 包含：网页设计稿（.pen）、产品文档、开发脚本、SEO 分析

## 目录说明
- `code/` — Python 脚本（设计稿操作、数据生成等）
- `design/` — 设计稿文件（.pen）及参考素材
- `docs/` — 产品需求文档、设计规划、SEO 分析
- `archive/` — 历史版本设计稿

## 开发约定
- git 仓库根在项目根，`.Codex/` 和 `archive/` 已 gitignore
- 设计稿 `design/` 中除 `图片素材/` 外均入库
- 产品文档 `docs/` 全部入库
- 生成截图 `code/exports/` 不入库
