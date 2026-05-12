#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def filter_collections(input_file='my_book_favorites_merged.md', output_file='my_book_favorites_collections.md'):
    """过滤MD文件，删除单卷，只保留合集"""

    # 定义单卷的关键词模式
    single_volume_keywords = [
        # 文学少女系列单卷
        '文学少女-恋爱插话集',
        '文学少女的追想画廊',
        '文学少女-见习生的',
        '见习文学少女',
        # 人类衰退之后系列单卷
        '人類は衰退しました⑨',
        '人類は衰退しました⑦',
        '人类衰退之后 照常运转',
        '人类衰退之后 悠闲报告',
        # 其他单卷
        'いもーとらいふ (上)',
        'いもーとらいふ (下)',
        '黄昏色的咏使 1',
        '笨蛋，测验，召唤兽 1',
    ]

    def is_single_volume(title):
        """判断是否是单卷"""
        # 检查是否包含单卷关键词
        for keyword in single_volume_keywords:
            if keyword in title:
                return True

        # 检查是否是"文学少女"与XXX的格式
        if '"文学少女"与' in title:
            return True

        return False

    # 读取输入文件
    with open(input_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    # 处理文件
    output_lines = []
    i = 0

    while i < len(lines):
        line = lines[i]

        # 处理10分和9分部分（标题+引用块格式）
        if line.startswith('### '):
            title = line[4:].strip()

            if is_single_volume(title):
                # 跳过这个条目（标题、空行、引用块）
                i += 1
                # 跳过空行
                while i < len(lines) and lines[i].strip() == '':
                    i += 1
                # 跳过引用块
                if i < len(lines) and lines[i].startswith('> '):
                    i += 1
                # 跳过引用块后的空行
                while i < len(lines) and lines[i].strip() == '':
                    i += 1
                continue
            else:
                # 保留这个条目
                output_lines.append(line)
                i += 1
                continue

        # 处理8分部分（表格格式）
        elif line.startswith('| ') and '|' in line[2:]:
            # 检查是否是表头或分隔线
            if '作品名' in line or '---' in line:
                output_lines.append(line)
                i += 1
                continue

            # 解析表格行
            parts = line.split('|')
            if len(parts) >= 3:
                title = parts[1].strip()

                if is_single_volume(title):
                    # 跳过这行
                    i += 1
                    continue
                else:
                    # 保留这行
                    output_lines.append(line)
                    i += 1
                    continue

        # 其他行直接保留
        else:
            output_lines.append(line)
            i += 1

    # 统计过滤后的数量
    collections_10 = 0
    collections_9 = 0
    collections_8 = 0
    current_section = None

    for line in output_lines:
        if '## 🏆 10 分' in line:
            current_section = '10'
        elif '## ⭐ 9 分' in line:
            current_section = '9'
        elif '## ✨ 8 分' in line:
            current_section = '8'
        elif line.startswith('### '):
            if current_section == '10':
                collections_10 += 1
            elif current_section == '9':
                collections_9 += 1
        elif line.startswith('| ') and '作品名' not in line and '---' not in line and line.strip() != '|':
            if current_section == '8':
                collections_8 += 1

    # 更新统计信息
    total = collections_10 + collections_9 + collections_8
    avg_score = (10 * collections_10 + 9 * collections_9 + 8 * collections_8) / total if total > 0 else 0

    # 重写统计部分
    final_lines = []
    in_stats = False
    stats_updated = False

    for line in output_lines:
        if '## 📊 统计' in line:
            in_stats = True
            final_lines.append(line)
            continue

        if in_stats and '|' in line and ('📖' in line or '📈' in line or '🏆' in line or '⭐' in line or '✨' in line):
            # 跳过原来的统计行，稍后会添加新的
            continue

        if in_stats and '|:-----|-----:|' in line:
            # 在分隔线前添加新的统计行
            final_lines.append(f'| 📖 总数 | **{total}** 本 |\n')
            final_lines.append(f'| 📈 平均分 | **{avg_score:.1f}** |\n')
            final_lines.append(f'| 🏆 10分满分 | **{collections_10}** 本 |\n')
            final_lines.append(f'| ⭐ 9分 | **{collections_9}** 本 |\n')
            final_lines.append(f'| ✨ 8分 | **{collections_8}** 本 |\n')
            final_lines.append('\n')
            final_lines.append(line)
            stats_updated = True
            in_stats = False
            continue

        final_lines.append(line)

    # 写入输出文件
    with open(output_file, 'w', encoding='utf-8') as f:
        f.writelines(final_lines)

    print(f"已生成 {output_file}")
    print(f"\n过滤结果:")
    print(f"  10分合集: {collections_10} 本")
    print(f"  9分合集: {collections_9} 本")
    print(f"  8分合集: {collections_8} 本")
    print(f"  总计: {total} 本")

if __name__ == '__main__':
    filter_collections()
