#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv

def generate_book_markdown(input_file='bgm_book_list_8plus_merged.csv', output_file='my_book_favorites_merged.md'):
    """生成合并后的书籍喜好清单的Markdown文件"""

    # 读取数据
    books = []
    with open(input_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            books.append({
                'name': row['书籍名称'],
                'score': int(row['评分']),
                'comment': row['短评']
            })

    # 按评分排序
    books.sort(key=lambda x: x['score'], reverse=True)

    # 分组
    books_10 = [b for b in books if b['score'] == 10]
    books_9 = [b for b in books if b['score'] == 9]
    books_8 = [b for b in books if b['score'] == 8]

    # 统计
    scores = [b['score'] for b in books]
    avg_score = sum(scores) / len(scores) if scores else 0

    score_labels = {
        10: ('🏆', '神作'),
        9: ('⭐', '优秀'),
        8: ('✨', '良好')
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# 📚 我的书籍喜好清单\n\n")
        f.write("> ✨ 评分 8 分及以上的书籍，按评分排序（合并版）\n\n")
        f.write("---\n\n")

        # 统计信息
        f.write("## 📊 统计\n\n")
        f.write("| 指标 | 数值 |\n")
        f.write("|:-----|-----:|\n")
        f.write(f"| 📖 总数 | **{len(books)}** 本 |\n")
        f.write(f"| 📈 平均分 | **{avg_score:.1f}** |\n")
        f.write(f"| 🏆 10分满分 | **{scores.count(10)}** 本 |\n")
        f.write(f"| ⭐ 9分 | **{scores.count(9)}** 本 |\n")
        f.write(f"| ✨ 8分 | **{scores.count(8)}** 本 |\n\n")
        f.write("---\n\n")

        # 10分
        if books_10:
            emoji, label = score_labels[10]
            f.write(f"## {emoji} {10} 分 · {label}\n\n")
            for book in books_10:
                f.write(f"### {book['name']}\n\n")
                if book['comment'] != '无短评':
                    f.write(f"> 💬 {book['comment']}\n")
                else:
                    f.write("> --\n")
                f.write("\n")
            f.write("---\n\n")

        # 9分
        if books_9:
            emoji, label = score_labels[9]
            f.write(f"## {emoji} {9} 分 · {label}\n\n")
            for book in books_9:
                f.write(f"### {book['name']}\n\n")
                if book['comment'] != '无短评':
                    f.write(f"> 💬 {book['comment']}\n")
                else:
                    f.write("> --\n")
                f.write("\n")
            f.write("---\n\n")

        # 8分 - 表格形式
        if books_8:
            emoji, label = score_labels[8]
            f.write(f"## {emoji} {8} 分 · {label}\n\n")
            f.write("| 作品名 | 短评 |\n")
            f.write("|--------|------|\n")
            for book in books_8:
                comment = book['comment'] if book['comment'] != '无短评' else '--'
                # 转义管道符
                name = book['name'].replace('|', '\\|')
                comment = comment.replace('|', '\\|')
                f.write(f"| {name} | {comment} |\n")
            f.write("\n---\n\n")

        f.write("<div align=\"center\">\n\n")
        f.write("*数据来源：[Bangumi 番组计划](https://bgm.tv)*\n\n")
        f.write("</div>\n")

    print(f"已生成 {output_file}")

if __name__ == '__main__':
    generate_book_markdown()
