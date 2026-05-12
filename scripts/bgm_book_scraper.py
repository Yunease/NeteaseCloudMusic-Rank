#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
from bs4 import BeautifulSoup
import time
import re
import csv

def scrape_book_list():
    """爬取Bangumi书籍收藏列表，只保留8分及以上"""

    base_url = "https://bgm.tv/book/list/yunease/collect"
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

def save_to_csv(book_list, filename='bgm_book_list_8plus.csv'):
    """保存到CSV文件"""
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['书籍名称', '评分', '短评'])

        for book in book_list:
            writer.writerow([book['name'], book['score'], book['comment']])

    print(f"\n数据已保存到 {filename}")

if __name__ == '__main__':
    print("开始爬取Bangumi书籍收藏列表（8分及以上）...")
    print("=" * 50)

    book_list = scrape_book_list()

    if book_list:
        print(f"\n成功爬取 {len(book_list)} 本8分及以上书籍")

        # 按评分排序
        book_list.sort(key=lambda x: x['score'], reverse=True)

        save_to_csv(book_list)

        # 显示统计
        scores = [b['score'] for b in book_list]
        print(f"\n统计:")
        print(f"  10分: {scores.count(10)} 本")
        print(f"  9分: {scores.count(9)} 本")
        print(f"  8分: {scores.count(8)} 本")

        print("\n前10条数据预览:")
        print("-" * 50)
        for i, book in enumerate(book_list[:10], 1):
            print(f"{i}. [{book['score']}分] {book['name']}")
    else:
        print("未找到8分及以上的书籍")
