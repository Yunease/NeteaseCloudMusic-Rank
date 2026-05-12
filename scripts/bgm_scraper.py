#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
from bs4 import BeautifulSoup
import time
import re

def scrape_bgm_list():
    """爬取Bangumi动画收藏列表"""

    base_url = "https://bgm.tv/anime/list/938070/collect"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    all_anime = []
    page = 1

    while True:
        print(f"正在爬取第 {page} 页...")

        # 构建URL
        url = f"{base_url}?page={page}" if page > 1 else base_url

        try:
            response = requests.get(url, headers=headers, timeout=30)
            response.raise_for_status()
            response.encoding = 'utf-8'

            soup = BeautifulSoup(response.text, 'html.parser')

            # 查找所有动漫条目
            items = soup.find_all('li', class_='item')

            if not items:
                print(f"第 {page} 页没有找到数据，停止爬取")
                break

            for item in items:
                anime_info = {}

                # 1. 获取动漫名字
                title_elem = item.find('a', class_='l')
                if title_elem:
                    anime_info['name'] = title_elem.get_text(strip=True)
                else:
                    continue

                # 2. 获取评分
                star_elem = item.find('span', class_=re.compile(r'starlight stars\d+'))
                if star_elem:
                    # 从class中提取评分数字
                    star_class = star_elem.get('class', [])
                    for cls in star_class:
                        if cls.startswith('stars'):
                            anime_info['score'] = cls.replace('stars', '')
                            break
                else:
                    anime_info['score'] = '未评分'

                # 3. 获取短评
                comment_elem = item.find('div', class_='text')
                if comment_elem:
                    anime_info['comment'] = comment_elem.get_text(strip=True)
                else:
                    anime_info['comment'] = '无短评'

                all_anime.append(anime_info)
                print(f"  - {anime_info['name']}: {anime_info['score']}分")

            # 检查是否有下一页
            # 查找分页信息
            page_info = soup.find('span', class_='p_edge')
            if page_info:
                page_text = page_info.get_text()
                # 提取总页数，格式如 "( 1 / 11 )"
                match = re.search(r'(\d+)\s*/\s*(\d+)', page_text)
                if match:
                    current_page = int(match.group(1))
                    total_pages = int(match.group(2))
                    if current_page >= total_pages:
                        print("已到达最后一页")
                        break

            page += 1
            # 添加延时，避免请求过快
            time.sleep(2)

        except requests.RequestException as e:
            print(f"请求错误: {e}")
            break
        except Exception as e:
            print(f"解析错误: {e}")
            break

    return all_anime

def save_to_csv(anime_list, filename='bgm_anime_list.csv'):
    """保存到CSV文件"""
    import csv

    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['动漫名称', '评分', '短评'])

        for anime in anime_list:
            writer.writerow([anime['name'], anime['score'], anime['comment']])

    print(f"\n数据已保存到 {filename}")

def save_to_txt(anime_list, filename='bgm_anime_list.txt'):
    """保存到TXT文件"""
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("Bangumi动画收藏列表\n")
        f.write("=" * 80 + "\n\n")

        for i, anime in enumerate(anime_list, 1):
            f.write(f"{i}. {anime['name']}\n")
            f.write(f"   评分: {anime['score']}\n")
            f.write(f"   短评: {anime['comment']}\n")
            f.write("-" * 80 + "\n")

    print(f"数据已保存到 {filename}")

if __name__ == '__main__':
    print("开始爬取Bangumi动画收藏列表...")
    print("=" * 50)

    anime_list = scrape_bgm_list()

    if anime_list:
        print(f"\n成功爬取 {len(anime_list)} 部动画")

        # 保存到文件
        save_to_csv(anime_list)
        save_to_txt(anime_list)

        # 显示前5条数据
        print("\n前5条数据预览:")
        print("-" * 50)
        for i, anime in enumerate(anime_list[:5], 1):
            print(f"{i}. {anime['name']}")
            print(f"   评分: {anime['score']}")
            print(f"   短评: {anime['comment']}")
            print()
    else:
        print("未找到任何数据")
