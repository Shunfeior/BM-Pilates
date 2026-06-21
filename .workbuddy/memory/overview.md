# 按钮文本全量修复报告 — 2026-06-17

## 根因定位

之前扫描 `readDepth=5` 不够深。Dashboard 的 Quick Action 按钮嵌套在 6+ 层级（Dashboard → Content Body → Quick Actions → Action Buttons → Btn-* → Text），**全部 6 个 Dashboard 变体**的按钮文本都被遗漏。

用户指出的「完成任务」Modal 就是 Dashboard-Tasks-Drawer 里的 `10:3624` "确认构建"，`textAutoResize: "HEIGHT"`（固定宽度100px）。

## 修复结果

| 轮次 | 节点数 | 来源 |
|------|:--:|------|
| 第1轮 | 30 | 各页面 Btn-Cancel/Btn-Upload/Btn-Delete 等 |
| 第2轮 | 10 | Toggle/Search/Select 按钮 |
| 第3轮 | 35 | **Dashboard 6 变体** |
| **总计** | **75** | |

### 第3轮明细
- Dashboard (2:3): 5 Quick Actions
- Dashboard-Preview-Build (10:1491): 5 + 2 Modal
- Dashboard-Publish-Confirm (10:1644): 5 + 2 Modal
- Dashboard-Tasks-Drawer (10:3465): 5 + 1 Modal
- Dashboard-GEO-Drawer (10:3628): 5 + 1 Modal
- Dashboard-Activity-Drawer (10:3791): 5 + 1 Modal

## 验证
- `2:147` "新增课程" → WIDTH_AND_HEIGHT, width=52 ✓
- `10:1846` "确认构建" → WIDTH_AND_HEIGHT, width=52 ✓ 
- `10:3950` "确认构建" → WIDTH_AND_HEIGHT, width=52 ✓
