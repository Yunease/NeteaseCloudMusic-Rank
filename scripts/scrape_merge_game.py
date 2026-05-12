#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
from bs4 import BeautifulSoup
import time
import re
import csv

def scrape_game_list(base_url):
    """爬取Bangumi游戏收藏列表，只保留8分及以上"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    all_games = []
    page = 1

    while True:
        print(f"正在爬取第 {page} 页...")

        url = f"{base_url}?page={page}" if page > 1 else base_url

        try:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            response.encoding = 'utf-8'

            soup = BeautifulSoup(response.text, 'html.parser')
            items = soup.find_all('li', class_='item')

            if not items:
                print(f"第 {page} 页没有数据，停止爬取")
                break

            for item in items:
                game_info = {}

                # 获取游戏名
                title_elem = item.find('a', class_='l')
                if title_elem:
                    game_info['name'] = title_elem.get_text(strip=True)
                else:
                    continue

                # 获取评分
                star_elem = item.find('span', class_=re.compile(r'starlight stars\d+'))
                if star_elem:
                    star_class = star_elem.get('class', [])
                    for cls in star_class:
                        if cls.startswith('stars'):
                            score = int(cls.replace('stars', ''))
                            game_info['score'] = score
                            break
                else:
                    continue  # 跳过未评分的

                # 只保留8分及以上
                if game_info['score'] < 8:
                    continue

                # 获取短评
                comment_elem = item.find('div', class_='text')
                if comment_elem:
                    game_info['comment'] = comment_elem.get_text(strip=True)
                else:
                    game_info['comment'] = '无短评'

                all_games.append(game_info)
                print(f"  - [{game_info['score']}分] {game_info['name']}")

            # 检查分页
            page_info = soup.find('span', class_='p_edge')
            if page_info:
                page_text = page_info.get_text()
                match = re.search(r'(\d+)\s*/\s*(\d+)', page_text)
                if match:
                    current_page = int(match.group(1))
                    total_pages = int(match.group(2))
                    if current_page >= total_pages:
                        print("已到达最后一页")
                        break

            page += 1
            time.sleep(2)

        except requests.RequestException as e:
            print(f"请求错误: {e}")
            break
        except Exception as e:
            print(f"解析错误: {e}")
            break

    return all_games

def merge_games(games1, games2):
    """合并两个游戏列表，智能处理短评"""

    # 创建字典，以游戏名为键
    game_dict = {}

    # 先添加第一个列表的游戏
    for game in games1:
        game_dict[game['name']] = game.copy()

    # 添加第二个列表的游戏
    for game in games2:
        name = game['name']
        if name not in game_dict:
            # 如果不存在，直接添加
            game_dict[name] = game.copy()
        else:
            # 如果已存在，处理短评
            existing = game_dict[name]
            existing_comment = existing['comment']
            new_comment = game['comment']

            # 如果两个都有短评，保留第一个（已存在的）
            if existing_comment != '无短评' and new_comment != '无短评':
                pass  # 保留现有的
            # 如果只有新的有短评，使用新的
            elif existing_comment == '无短评' and new_comment != '无短评':
                existing['comment'] = new_comment
            # 如果只有现有的有短评，保留现有的
            # 如果两个都没有短评，保留现有的

    # 转换回列表并按评分排序
    merged_list = list(game_dict.values())
    merged_list.sort(key=lambda x: x['score'], reverse=True)

    return merged_list

def save_to_csv(game_list, filename='bgm_game_list_8plus.csv'):
    """保存到CSV文件"""
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['游戏名称', '评分', '短评'])

        for game in game_list:
            writer.writerow([game['name'], game['score'], game['comment']])

    print(f"\n数据已保存到 {filename}")

def generate_markdown(csv_file='bgm_game_list_8plus.csv', md_file='my_game_favorites.md'):
    """从CSV生成Markdown文件"""

    # 读取数据
    games = []
    with open(csv_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            games.append({
                'name': row['游戏名称'],
                'score': int(row['评分']),
                'comment': row['短评']
            })

    # 按评分排序
    games.sort(key=lambda x: x['score'], reverse=True)

    # 分组
    games_10 = [g for g in games if g['score'] == 10]
    games_9 = [g for g in games if g['score'] == 9]
    games_8 = [g for g in games if g['score'] == 8]

    # 统计
    scores = [g['score'] for g in games]
    avg_score = sum(scores) / len(scores) if scores else 0

    score_labels = {
        10: ('🏆', '神作'),
        9: ('⭐', '优秀'),
        8: ('✨', '良好')
    }

    with open(md_file, 'w', encoding='utf-8') as f:
        f.write("# 🎮 我的游戏喜好清单\n\n")
        f.write("> ✨ 评分 8 分及以上的游戏，按评分排序（合并版）\n\n")
        f.write("---\n\n")

        # 统计信息
        f.write("## 📊 统计\n\n")
        f.write("| 指标 | 数值 |\n")
        f.write("|:-----|-----:|\n")
        f.write(f"| 🎮 总数 | **{len(games)}** 款 |\n")
        f.write(f"| 📈 平均分 | **{avg_score:.1f}** |\n")
        f.write(f"| 🏆 10分满分 | **{scores.count(10)}** 款 |\n")
        f.write(f"| ⭐ 9分 | **{scores.count(9)}** 款 |\n")
        f.write(f"| ✨ 8分 | **{scores.count(8)}** 款 |\n\n")
        f.write("---\n\n")

        # 10分
        if games_10:
            emoji, label = score_labels[10]
            f.write(f"## {emoji} {10} 分 · {label}\n\n")
            for game in games_10:
                f.write(f"### {game['name']}\n\n")
                if game['comment'] != '无短评':
                    f.write(f"> 💬 {game['comment']}\n")
                else:
                    f.write("> --\n")
                f.write("\n")
            f.write("---\n\n")

        # 9分
        if games_9:
            emoji, label = score_labels[9]
            f.write(f"## {emoji} {9} 分 · {label}\n\n")
            for game in games_9:
                f.write(f"### {game['name']}\n\n")
                if game['comment'] != '无短评':
                    f.write(f"> 💬 {game['comment']}\n")
                else:
                    f.write("> --\n")
                f.write("\n")
            f.write("---\n\n")

        # 8分 - 表格形式
        if games_8:
            emoji, label = score_labels[8]
            f.write(f"## {emoji} {8} 分 · {label}\n\n")
            f.write("| 作品名 | 短评 |\n")
            f.write("|--------|------|\n")
            for game in games_8:
                comment = game['comment'] if game['comment'] != '无短评' else '--'
                name = game['name'].replace('|', '\\|')
                comment = comment.replace('|', '\\|')
                f.write(f"| {name} | {comment} |\n")
            f.write("\n---\n\n")

        f.write("<div align=\"center\">\n\n")
        f.write("*数据来源：[Bangumi 番组计划](https://bgm.tv)*\n\n")
        f.write("</div>\n")

    print(f"已生成 {md_file}")

if __name__ == '__main__':
    print("=" * 60)
    print("爬取游戏列表并合并")
    print("=" * 60)

    # 1. 爬取第一个游戏列表
    print("\n[1/3] 爬取第一个游戏列表 (938070)...")
    games1 = scrape_game_list("https://bgm.tv/game/list/938070/collect")
    print(f"爬取到 {len(games1)} 款8分及以上游戏")

    # 2. 爬取第二个游戏列表
    print("\n[2/3] 爬取第二个游戏列表 (yunease)...")
    games2 = scrape_game_list("https://bgm.tv/game/list/yunease/collect")
    print(f"爬取到 {len(games2)} 款8分及以上游戏")

    # 3. 合并数据
    print("\n[3/3] 合并数据...")
    merged_games = merge_games(games1, games2)

    # 保存CSV
    save_to_csv(merged_games)

    # 生成Markdown
    generate_markdown()

    # 显示统计
    print("\n" + "=" * 60)
    print("合并完成！")
    print("=" * 60)
    print(f"第一个列表: {len(games1)} 款")
    print(f"第二个列表: {len(games2)} 款")
    print(f"合并后总数: {len(merged_games)} 款")

    scores = [g['score'] for g in merged_games]
    print(f"\n评分分布:")
    print(f"  10分: {scores.count(10)} 款")
    print(f"  9分: {scores.count(9)} 款")
    print(f"  8分: {scores.count(8)} 款")
