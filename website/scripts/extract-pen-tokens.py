#!/usr/bin/env python3
"""
从 .pen 文件提取设计 Token（颜色/字号/间距/圆角）
用法: python3 scripts/extract-pen-tokens.py
"""

import json
import sys
from pathlib import Path


def extract_tokens(pen_file: str) -> None:
    """提取 .pen 文件中的设计变量"""
    pen_path = Path(pen_file)
    if not pen_path.exists():
        print(f"❌ 文件不存在: {pen_file}")
        sys.exit(1)

    with open(pen_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    variables = data.get('variables', {})

    print("=" * 60)
    print(f"设计 Token 提取结果 — {pen_path.name}")
    print("=" * 60)

    # 按类别分组输出
    categories = {
        'color': '颜色',
        'font': '字体',
        'fontSize': '字号',
        'spacing': '间距',
        'radius': '圆角',
    }

    for key, val in sorted(variables.items()):
        if isinstance(val, list):
            for v in val:
                theme = v.get('theme', {}).get('Mode', 'default')
                value = v.get('value', '?')
                print(f"  {key} [{theme}]: {value}")
        elif isinstance(val, dict):
            theme = val.get('theme', {}).get('Mode', 'default')
            value = val.get('value', '?')
            print(f"  {key} [{theme}]: {value}")
        else:
            print(f"  {key}: {val}")

    print("=" * 60)
    print(f"共提取 {len(variables)} 个变量")


if __name__ == '__main__':
    pen_file = sys.argv[1] if len(sys.argv) > 1 else '../design/BM-Pilates-Design-v1.4.pen'
    extract_tokens(pen_file)
