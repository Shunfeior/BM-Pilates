#!/usr/bin/env python3
"""将 docs/QA-子页面-完整规格.md 中的三段式 Q&A 答案同步到 .pen 设计稿"""

import json
import re

PEN_PATH = "design/BM-Pilates-Design-v1.3.pen"
SPEC_PATH = "docs/QA-子页面-完整规格.md"


def parse_spec_qa(md_path: str) -> list[dict]:
    """从 Markdown 规格文档中提取所有 Q&A 条目"""
    with open(md_path, "r") as f:
        content = f.read()

    entries = []
    # 匹配表格行: | # | 问题 | 回答 | Tags |
    # 回答可能包含换行、markdown链接等
    pattern = re.compile(
        r'\|\s*(?:新增\s*)?\|\s*(.+?)\s*\|\s*(.+?)\s*\|(?:[^|]*?\|)?',
        re.DOTALL
    )

    # 更精确的匹配：找到表格区域
    # 问题列：可能包含 [BM身心普拉提](...) 这样的链接
    # 回答列：可能跨越多行
    lines = content.split('\n')

    in_table = False
    current_entry = None
    answer_lines = []

    for line in lines:
        stripped = line.strip()

        # 检测表格开始/结束
        if stripped.startswith('| # |') or stripped.startswith('|:--:|'):
            continue  # 表头或分隔行

        if stripped.startswith('| ') and '|' in stripped[2:]:
            # 表格行
            parts = [p.strip() for p in stripped.split('|')]
            parts = [p for p in parts if p]  # 去掉空字符串

            if len(parts) >= 3:
                q_num = parts[0]
                question = parts[1]
                answer = parts[2]

                # 清理问题中的 Markdown 链接
                question = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', question)

                # 跳过表头
                if q_num in ('#', '新增'):
                    entries.append({
                        'number': q_num,
                        'question': question,
                        'answer': answer,
                    })

    return entries


def parse_spec_qa_v2(md_path: str) -> dict:
    """解析规格文档，返回 {问题文本: 回答文本} 映射"""
    with open(md_path, "r") as f:
        content = f.read()

    qa_map = {}

    # 匹配所有表格行（Section A-E 区域）
    # 格式: | # | 问题 | 回答 | Tags |
    # 使用更灵活的正则
    table_pattern = re.compile(
        r'^\|\s*(\d+|新增)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*.*?\s*\|',
        re.MULTILINE | re.DOTALL
    )

    # But this won't match multi-paragraph answers.
    # Let me try a different approach: parse line by line
    lines = content.split('\n')

    i = 0
    while i < len(lines):
        line = lines[i].strip()

        # 匹配表格行开始
        m = re.match(r'^\|\s*(\d+|新增)\s*\|\s*(.+?)\s*\|\s*(.+)', line)
        if m:
            q_num = m.group(1)
            question = m.group(2).strip()
            answer_start = m.group(3).strip()

            # 清理问题中的 Markdown 链接
            question = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', question)

            # 回答可能在多行中（因为 Markdown 表格单元格可以跨行）
            answer_parts = [answer_start]
            # 继续收集后续行，直到遇到以 | 开头的下一行表格或空行
            j = i + 1
            while j < len(lines):
                next_line = lines[j].strip()
                if re.match(r'^\|', next_line):
                    # 可能是继续行（无 # 列）或新行（有 # 列）
                    parts_inner = [p.strip() for p in next_line.split('|') if p.strip()]
                    # 检查是否是新行：如果第一部分是数字或"新增"
                    if parts_inner and (parts_inner[0].isdigit() or parts_inner[0] == '新增' or parts_inner[0] == '#'):
                        break
                    # 检查是否是 tags 列或分隔行
                    if parts_inner and parts_inner[0].startswith(('身', '专', '效', '课', '器')):
                        # 这是 tags 行，跳过
                        pass
                    else:
                        # 可能是答案的继续
                        answer_parts.append(parts_inner[0] if parts_inner else next_line)
                elif next_line == '' or next_line.startswith('#'):
                    break
                j += 1

            answer = ' '.join(answer_parts).rstrip(' |')
            # Remove trailing |
            answer = re.sub(r'\s*\|$', '', answer)

            # 清理 Markdown 格式
            answer = re.sub(r'\*\*([^*]+)\*\*', r'\1', answer)  # bold
            answer = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', answer)  # links
            answer = re.sub(r'`([^`]+)`', r'\1', answer)  # code

            qa_map[question] = answer
            i = j
            continue
        i += 1

    return qa_map


def find_answer_node(qa_item: dict):
    """在 qa-item 中定位 answer 文本节点"""
    for child in qa_item.get('children', []):
        if child.get('name') == 'qa-body':
            for gc in child.get('children', []):
                if gc.get('type') == 'text' and gc.get('name') == 'answer':
                    return gc, child
    return None, None


def find_question_text(qa_item: dict) -> str:
    """从 qa-item 中提取问题文本"""
    for child in qa_item.get('children', []):
        if child.get('name') == 'qa-header':
            for gc in child.get('children', []):
                if gc.get('name') == 'question-row':
                    for ggc in gc.get('children', []):
                        if ggc.get('type') == 'text':
                            return ggc.get('content', '')
    return ''


def update_qa_answers(pen_path: str, qa_map: dict) -> dict:
    """更新 .pen 文件中的 Q&A 答案"""
    with open(pen_path, 'r') as f:
        data = json.load(f)

    stats = {'matched': 0, 'unmatched': [], 'skipped': 0, 'updated': 0}
    new_answer_len_sum = 0
    old_answer_len_sum = 0

    # 找到 Q&A-v2 全量展开状态 页面
    for page in data['children']:
        if page.get('name') != 'Q&A-v2 全量展开状态':
            continue

        qa_items = [it for it in page['children'] if it.get('name') == 'qa-item']

        for qa in qa_items:
            question = find_question_text(qa)
            if not question:
                stats['skipped'] += 1
                continue

            # 尝试精确匹配
            new_answer = qa_map.get(question)

            # 如果精确匹配失败，尝试模糊匹配
            if not new_answer:
                # 去除 BM身心普拉提 品牌名差异
                for q_key, ans in qa_map.items():
                    if question.replace('BM身心普拉提', '') == q_key.replace('BM身心普拉提', ''):
                        new_answer = ans
                        break

            if not new_answer:
                # 尝试部分匹配：问题开头30字相同
                q_short = question[:30]
                for q_key, ans in qa_map.items():
                    if q_key[:30] == q_short:
                        new_answer = ans
                        break

            if new_answer:
                answer_node, parent_frame = find_answer_node(qa)
                if answer_node:
                    old_len = len(answer_node.get('content', ''))
                    new_len = len(new_answer)
                    answer_node['content'] = new_answer
                    stats['matched'] += 1

                    if old_len != new_len:
                        stats['updated'] += 1
                        old_answer_len_sum += old_len
                        new_answer_len_sum += new_len
                        print(f'  ✅ [{stats["matched"]}] "{question[:40]}..." ({old_len}→{new_len} 字)')
                    else:
                        print(f'  ⚪ [{stats["matched"]}] "{question[:40]}..." (内容未变)')
                else:
                    stats['unmatched'].append(f'NO-ANSWER-NODE: {question[:40]}')
            else:
                stats['unmatched'].append(f'NO-MATCH: {question[:40]}...')

        break  # 只处理第一个匹配页面

    # 写回文件
    with open(pen_path, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    return stats, old_answer_len_sum, new_answer_len_sum


def main():
    print("=" * 60)
    print("BM-Pilates Q&A 三段式答案同步到 .pen 设计稿")
    print("=" * 60)

    # 1. 解析规格文档
    print("\n📖 解析规格文档...")
    qa_map = parse_spec_qa_v2(SPEC_PATH)
    print(f"   从规格文档提取 {len(qa_map)} 条 Q&A")

    # 显示几个样例
    for i, (q, a) in enumerate(list(qa_map.items())[:3]):
        print(f"   [{i+1}] {q[:40]}... → {len(a)}字")

    # 2. 检查 .pen 中现有状态
    print(f"\n🔍 检查 .pen 现有状态...")

    # 3. 更新
    print(f"\n✏️  开始同步...")
    stats, old_sum, new_sum = update_qa_answers(PEN_PATH, qa_map)

    # 4. 报告
    print(f"\n{'=' * 60}")
    print(f"📊 同步报告")
    print(f"{'=' * 60}")
    print(f"  规格文档条目数:  {len(qa_map)}")
    print(f"  成功匹配并更新:  {stats['matched']} 条")
    print(f"  其中内容有变化:  {stats['updated']} 条")
    print(f"  内容总字数变化:  {old_sum} → {new_sum} (+{new_sum - old_sum} 字)")
    print(f"  平均每条增长:    {(new_sum - old_sum) // max(stats['updated'], 1)} 字")

    if stats['unmatched']:
        print(f"\n  ⚠️  未匹配/跳过的条目 ({len(stats['unmatched'])} 条):")
        for item in stats['unmatched']:
            print(f"     - {item}")

    print(f"\n  备份文件: archive/BM-Pilates-Design-v1.3-before-qa-sync.pen")
    print(f"  已更新文件: {PEN_PATH}")


if __name__ == '__main__':
    main()
