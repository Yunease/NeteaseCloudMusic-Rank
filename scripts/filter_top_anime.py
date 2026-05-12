#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv

def filter_top_anime(input_file='bgm_anime_list.csv', min_score=8):
    """筛选高评分动漫"""

    top_anime = []

    with open(input_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            score = row['评分']
            # 跳过未评分的
            if score == '未评分':
                continue
            try:
                if int(score) >= min_score:
                    top_anime.append({
                        'name': row['动漫名称'],
                        'score': int(score),
                        'comment': row['短评']
                    })
            except ValueError:
                continue

    # 按评分从高到低排序
    top_anime.sort(key=lambda x: x['score'], reverse=True)
    return top_anime

def generate_markdown(anime_list, output_file='my_favorites.md'):
    """生成Markdown格式的喜好列表"""

    score_labels = {
        10: ('🏆', '神作'),
        9: ('⭐', '优秀'),
        8: ('✨', '良好')
    }

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("# 🎬 我的动漫喜好清单\n\n")
        f.write("> ✨ 评分 8 分及以上的动漫，按评分排序\n\n")
        f.write("---\n\n")

        # 统计信息
        scores = [a['score'] for a in anime_list]
        avg_score = sum(scores) / len(scores) if scores else 0

        f.write("## 📊 统计\n\n")
        f.write("| 指标 | 数值 |\n")
        f.write("|:-----|-----:|\n")
        f.write(f"| 📺 总数 | **{len(anime_list)}** 部 |\n")
        f.write(f"| 📈 平均分 | **{avg_score:.1f}** |\n")
        f.write(f"| 🏆 10分满分 | **{scores.count(10)}** 部 |\n")
        f.write(f"| ⭐ 9分 | **{scores.count(9)}** 部 |\n")
        f.write(f"| ✨ 8分 | **{scores.count(8)}** 部 |\n\n")

        f.write("---\n\n")

        # 按评分分组展示
        for score in [10, 9, 8]:
            group = [a for a in anime_list if a['score'] == score]
            if not group:
                continue

            emoji, label = score_labels[score]
            f.write(f"## {emoji} {score} 分 · {label}\n\n")

            for anime in group:
                f.write(f"### {anime['name']}\n\n")
                if anime['comment'] != '无短评':
                    f.write(f"> 💬 {anime['comment']}\n")
                else:
                    f.write("> --\n")
                f.write("\n")

            f.write("---\n\n")

        f.write("<div align=\"center\">\n\n")
        f.write("*数据来源：[Bangumi 番组计划](https://bgm.tv)*\n\n")
        f.write("</div>\n")

    print(f"已生成 {output_file}")

if __name__ == '__main__':
    print("筛选8分及以上动漫...\n")

    top_anime = filter_top_anime()

    # 打印结果
    for i, anime in enumerate(top_anime, 1):
        print(f"{i}. [{anime['score']}分] {anime['name']}")

    print(f"\n共 {len(top_anime)} 部动漫")

    # 生成Markdown文件
    generate_markdown(top_anime)
