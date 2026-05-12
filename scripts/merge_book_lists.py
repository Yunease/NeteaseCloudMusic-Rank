#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
from bs4 import BeautifulSoup
import time
import re
import csv

def scrape_book_list(base_url):
    """爬取Bangumi书籍收藏列表，只保留8分及以上"""

    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    all_books = []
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
                book_info = {}

                # 获取书名
                title_elem = item.find('a', class_='l')
                if title_elem:
                    book_info['name'] = title_elem.get_text(strip=True)
                else:
                    continue

                # 获取评分
                star_elem = item.find('span', class_=re.compile(r'starlight stars\d+'))
                if star_elem:
                    star_class = star_elem.get('class', [])
                    for cls in star_class:
                        if cls.startswith('stars'):
                            score = int(cls.replace('stars', ''))
                            book_info['score'] = score
                            break
                else:
                    continue  # 跳过未评分的

                # 只保留8分及以上
                if book_info['score'] < 8:
                    continue

                # 获取短评
                comment_elem = item.find('div', class_='text')
                if comment_elem:
                    book_info['comment'] = comment_elem.get_text(strip=True)
                else:
                    book_info['comment'] = '无短评'

                all_books.append(book_info)
                print(f"  - [{book_info['score']}分] {book_info['name']}")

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

    return all_books

def load_csv(filename):
    """从CSV文件加载数据"""
    books = []
    try:
        with open(filename, 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            for row in reader:
                books.append({
                    'name': row['书籍名称'],
                    'score': int(row['评分']),
                    'comment': row['短评']
                })
    except FileNotFoundError:
        print(f"文件 {filename} 不存在，将创建新文件")
    return books

def save_to_csv(book_list, filename):
    """保存到CSV文件"""
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['书籍名称', '评分', '短评'])

        for book in book_list:
            writer.writerow([book['name'], book['score'], book['comment']])

    print(f"数据已保存到 {filename}")

def merge_books(existing_books, new_books):
    """合并两个书籍列表，删除重复项（根据书名）"""

    # 创建一个字典，以书名为键
    book_dict = {}

    # 先添加已有的书籍
    for book in existing_books:
        book_dict[book['name']] = book

    # 添加新书籍，如果已存在则跳过
    added_count = 0
    for book in new_books:
        if book['name'] not in book_dict:
            book_dict[book['name']] = book
            added_count += 1

    # 转换回列表
    merged_list = list(book_dict.values())

    # 按评分排序
    merged_list.sort(key=lambda x: x['score'], reverse=True)

    return merged_list, added_count

if __name__ == '__main__':
    print("=" * 60)
    print("爬取新书籍列表并合并")
    print("=" * 60)

    # 1. 加载已有的数据
    print("\n[1/3] 加载已有的书籍数据...")
    existing_books = load_csv('bgm_book_list_8plus.csv')
    print(f"已有 {len(existing_books)} 本书籍")

    # 2. 爬取新的数据
    print("\n[2/3] 爬取新的书籍列表...")
    new_url = "https://bgm.tv/book/list/938070/collect"
    new_books = scrape_book_list(new_url)
    print(f"爬取到 {len(new_books)} 本新的8分及以上书籍")

    # 3. 合并数据
    print("\n[3/3] 合并数据...")
    merged_books, added_count = merge_books(existing_books, new_books)

    # 保存合并后的数据
    save_to_csv(merged_books, 'bgm_book_list_8plus_merged.csv')

    # 显示统计
    print("\n" + "=" * 60)
    print("合并完成！")
    print("=" * 60)
    print(f"原有书籍: {len(existing_books)} 本")
    print(f"新爬取: {len(new_books)} 本")
    print(f"新增（去重后）: {added_count} 本")
    print(f"合并后总数: {len(merged_books)} 本")

    # 评分统计
    scores = [b['score'] for b in merged_books]
    print(f"\n评分分布:")
    print(f"  10分: {scores.count(10)} 本")
    print(f"  9分: {scores.count(9)} 本")
    print(f"  8分: {scores.count(8)} 本")

    # 显示新增的书籍
    if added_count > 0:
        print(f"\n新增的书籍:")
        print("-" * 60)
        existing_names = {b['name'] for b in existing_books}
        for book in merged_books:
            if book['name'] not in existing_names:
                print(f"  [{book['score']}分] {book['name']}")
