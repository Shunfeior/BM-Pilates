# BM Pilates 后台设计 — 第2稿

> 基于 `后台管理系统-统一规格.md` 补充完善后的后台管理设计稿。

## 文件索引

| 文件 | 说明 |
|------|------|
| `BM-Pilates-后台设计-第2稿.pen` | **主设计文件** — 包含全部 16 个后台管理页面 |
| `BM-Pilates-Design-v1.4.pen` | 第1稿（备份，保留原始版本） |
| `后台管理系统-统一规格.md` | 设计规格文档（16页完整规格） |
| `admin-design-spec-v2.json` | 设计系统 JSON（颜色/字体/间距/布局） |

## 页面清单（16页完整）

### 原有页面（11页）
| 页面 | 路由 | 位置 |
|------|------|------|
| 登录页 | `/admin/login` | NfO1y |
| 总览仪表盘 | `/admin/dashboard` | lUoog |
| 课程管理 | `/admin/content/courses` | N9AFc |
| Q&A 管理 | `/admin/content/qa` | YyBIU |
| 知识库管理 | `/admin/content/knowledge` | ggPHx |
| 导师管理 | `/admin/content/instructors` | mX15m |
| 媒体库 | `/admin/media` | mil9q |
| 审核中心(Q&A) | `/admin/review/qa` | T163M |
| 发布中心 | `/admin/publish` | V8OJ2r |
| 系统设置 | `/admin/settings/site` | X00Il |
| 版本历史 | `/admin/history` | KoZBc |

### 第2稿新增页面（5页）
| 页面 | 路由 | 位置 |
|------|------|------|
| 首页配置 | `/admin/pages/homepage` | iUaTu |
| 客户见证 | `/admin/content/testimonials` | vOePI |
| 导航与页脚 | `/admin/pages/navigation` | HCYRs |
| 翻译审核 | `/admin/review/translations` | PkkaV |
| SEO & GEO | `/admin/settings/seo-geo` | H6T1t |

### 已清理
| 项目 | 操作 |
|------|------|
| 【旧方案】后台管理-首页 v2 | 已删除（重复仪表盘） |

## 设计系统
- 侧边栏：260px，白色背景（`$admin-surface`）
- 顶栏：64px，白色背景 + 底部边框
- 卡片：直角（cornerRadius: 12），1px 边框（`$admin-border`）
- 激活态：浅绿背景（`$admin-accent-light`）+ 深绿文字（`$admin-accent`）
- 字体：Inter 全站统一
- 色彩：`$admin-bg`（#F8F9FA）页面底色
