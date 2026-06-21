#!/usr/bin/env python3
"""
修复 .pen 中 Q&A 答案的两个问题：
1. 去除答案末尾的 Tags 后缀（如 " | 身 效"）
2. 将三段式答案拆分为三个段落（用 \n\n 分隔）
"""

import json
import re

PEN_PATH = "design/BM-Pilates-Design-v1.3.pen"
SPEC_PATH = "docs/QA-子页面-完整规格.md"


def clean_tags(text: str) -> str:
    """去除末尾的 Tags 后缀，如 ' | 身 效' """
    # 格式: "... | 身 效 |" or "... | 身 |" or "... | 课 身 |"
    text = re.sub(r'\s*\|\s*(?:身|专|效|课|器)(?:\s+(?:身|专|效|课|器))*\s*\|?\s*$', '', text)
    return text.strip()


def split_into_paragraphs(text: str) -> str:
    """将三段式文本按语义拆分为三个段落"""
    # 按句号、问号、感叹号分割
    sentences = re.split(r'(?<=[。！？])', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if len(sentences) <= 3:
        # 已经是 3 句或更少，直接用空行隔开
        return '\n\n'.join(sentences)
    
    # 计算总字数，分为三等分
    total = sum(len(s) for s in sentences)
    target = total // 3
    
    # 找自然边界（在句号后分割，每段约 total/3 字）
    paragraphs = []
    current = []
    current_len = 0
    
    for s in sentences:
        current.append(s)
        current_len += len(s)
        
        if current_len >= target and len(paragraphs) < 2:
            # 只在还没凑够 3 段时才分割
            paragraphs.append(''.join(current))
            current = []
            current_len = 0
    
    # 最后一段
    if current:
        paragraphs.append(''.join(current))
    
    # 确保正好 3 段
    if len(paragraphs) < 3:
        return text
    elif len(paragraphs) > 3:
        # 合并最后几段
        while len(paragraphs) > 3:
            paragraphs[-2] += paragraphs[-1]
            paragraphs.pop()
    
    return '\n\n'.join(paragraphs)


def parse_clean_spec() -> dict:
    """重新解析规格文档，正确清理 Tags 列"""
    with open(SPEC_PATH, 'r') as f:
        lines = f.readlines()
    
    qa_map = {}
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        # 匹配表格行: | # | question | answer | tags |
        if line.startswith('| ') and not line.startswith('| #') and not line.startswith('|:--'):
            parts = line.split('|')
            # Remove empty first/last from split
            parts = [p.strip() for p in parts if p.strip()]
            
            if len(parts) >= 2:
                qid = parts[0]
                if not qid.strip().isdigit() and qid.strip() != '新增':
                    i += 1
                    continue
                    
                question = parts[1]
                # 答案在 parts[2]，Tags 在 parts[3]
                answer = parts[2] if len(parts) > 2 else ''
                
                # 如果有 Tags 列，那它就是多余内容（已经被我们剥离）
                # 但可能有多行答案
                j = i + 1
                while j < len(lines):
                    nl = lines[j].strip()
                    if nl.startswith('|'):
                        inner = [p.strip() for p in nl.split('|') if p.strip()]
                        # 检查是否是新行（有数字编号开头）
                        if inner and (inner[0].strip().isdigit() or inner[0].strip() == '新增'):
                            break
                        # 检查是否是 tags 相关行
                        if inner and re.match(r'^(?:身|专|效|课|器)(?:\s+(?:身|专|效|课|器))*$', inner[0]):
                            break
                        # 可能是答案的延续
                        if inner:
                            answer += ' ' + inner[0]
                    elif nl == '' or nl.startswith('##'):
                        break
                    j += 1
                
                # 清理 Markdown 格式
                question = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', question)
                answer = re.sub(r'\*\*([^*]+)\*\*', r'\1', answer)
                answer = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', answer)
                answer = re.sub(r'`([^`]+)`', r'\1', answer)
                
                # 清理末尾 Tags
                answer = clean_tags(answer)
                
                qa_map[question] = answer
                i = j - 1
        i += 1
    
    return qa_map


def find_question_text(qa_item) -> str:
    """从 qa-item 中提取问题文本"""
    for child in qa_item.get('children', []):
        if child.get('name') == 'qa-header':
            for gc in child.get('children', []):
                if gc.get('name') == 'question-row':
                    for ggc in gc.get('children', []):
                        if ggc.get('type') == 'text':
                            return ggc.get('content', '')
    return ''


def find_answer_node(qa_item):
    """在 qa-item 中定位 answer 文本节点"""
    for child in qa_item.get('children', []):
        if child.get('name') == 'qa-body':
            for gc in child.get('children', []):
                if gc.get('type') == 'text' and gc.get('name') == 'answer':
                    return gc
    return None


def main():
    print("=" * 60)
    print("修复 Q&A 答案：去标签 + 三段式分段")
    print("=" * 60)
    
    # 1. 解析干净的规格
    print("\n📖 重新解析规格文档（清理 Tags 列）...")
    spec_qa = parse_clean_spec()
    print(f"   提取 {len(spec_qa)} 条 Q&A")
    
    # 2. 加载 .pen
    with open(PEN_PATH, 'r') as f:
        data = json.load(f)
    
    # 3. 处理
    print("\n✏️  修复答案...")
    fixed_count = 0
    tagged_count = 0
    segmented_count = 0
    
    for page in data['children']:
        if page.get('name') != 'Q&A-v2 全量展开状态':
            continue
        
        qa_items = [it for it in page['children'] if it.get('name') == 'qa-item']
        
        for qa in qa_items:
            q_text = find_question_text(qa)
            if not q_text:
                continue
            
            answer_node = find_answer_node(qa)
            if not answer_node:
                continue
            
            current = answer_node.get('content', '')
            
            # Step 1: 清理 Tags 后缀
            cleaned = clean_tags(current)
            had_tags = cleaned != current
            
            # Step 2: 如果规格中有对应答案，用干净的版本；否则只清理
            matched = None
            for sq, sa in spec_qa.items():
                if q_text == sq or q_text.replace('BM身心普拉提', '') == sq.replace('BM身心普拉提', '') or q_text[:30] == sq[:30]:
                    matched = sa
                    break
            
            if matched:
                new_text = matched
            else:
                new_text = cleaned
            
            # Step 3: 分段（只对超过 120 字的答案）
            if len(new_text) > 120:
                new_text = split_into_paragraphs(new_text)
                segmented = True
            else:
                segmented = False
            
            changed = new_text != current
            if changed:
                answer_node['content'] = new_text
                fixed_count += 1
                if had_tags:
                    tagged_count += 1
                if segmented:
                    segmented_count += 1
                # 显示变化
                seg_marker = '§' if segmented else '-'
                tag_marker = 'T' if had_tags else '-'
                old_len = len(current)
                new_len = len(new_text)
                print(f'  [{tag_marker}{seg_marker}] "{q_text[:40]}..." ({old_len}→{new_len}字)')
        
        break  # 只处理第一个匹配页面
    
    # 4. 保存
    with open(PEN_PATH, 'w') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    # 5. 报告
    print(f"\n{'=' * 60}")
    print(f"📊 修复报告")
    print(f"{'=' * 60}")
    print(f"  修复条目数:     {fixed_count}")
    print(f"  清除 Tags 后缀: {tagged_count}")
    print(f"  三段式分段:     {segmented_count}")
    
    # 验证第一条
    print(f"\n🔍 验证第一条答案:")
    for page in data['children']:
        if page.get('name') != 'Q&A-v2 全量展开状态':
            continue
        qa_items = [it for it in page['children'] if it.get('name') == 'qa-item']
        qa = qa_items[0]
        ans_node = find_answer_node(qa)
        if ans_node:
            content = ans_node.get('content', '')
            # 显示段落结构
            paras = content.split('\n\n')
            print(f"  问题: {find_question_text(qa)}")
            print(f"  段落数: {len(paras)}")
            for pi, p in enumerate(paras):
                print(f"  段落 {pi+1} ({len(p)}字): {p[:80]}...")
        break
    
    print(f"\n  备份: archive/BM-Pilates-Design-v1.3-before-qa-sync.pen")


if __name__ == '__main__':
    main()
