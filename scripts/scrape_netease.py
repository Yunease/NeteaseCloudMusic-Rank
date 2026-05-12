#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import csv
import os
import re

def scrape_netease_music(uid):
    """爬取网易云音乐用户听歌排行"""

    url = f"https://music.163.com/api/v1/play/record?uid={uid}&type=0"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        response = requests.get(url, headers=headers, timeout=30)
        response.raise_for_status()
        data = response.json()

        if 'allData' not in data:
            print("未找到听歌数据")
            return []

        songs = []
        for i, item in enumerate(data['allData'], 1):
            song = item.get('song', {})
            song_info = {
                'rank': i,
                'name': song.get('name', ''),
                'id': song.get('id', ''),
                'artist': ', '.join([ar.get('name', '') for ar in song.get('ar', [])]),
                'album': song.get('al', {}).get('name', ''),
                'pic_url': song.get('al', {}).get('picUrl', ''),
                'play_count': item.get('playCount', 0),
                'score': item.get('score', 0)
            }
            songs.append(song_info)
            print(f"  {i}. {song_info['name']} - {song_info['artist']}")

        return songs

    except requests.RequestException as e:
        print(f"请求错误: {e}")
        return []
    except Exception as e:
        print(f"解析错误: {e}")
        return []

def download_image(url, filename):
    """下载图片"""
    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()
        with open(filename, 'wb') as f:
            f.write(response.content)
        return True
    except Exception as e:
        print(f"下载图片失败: {e}")
        return False

def save_to_csv(songs, filename='netease_music.csv'):
    """保存到CSV文件"""
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['排名', '音乐名', '歌手', '专辑', '音乐图片', '音乐链接', '播放次数'])

        for song in songs:
            # 音乐链接
            music_link = f"https://music.163.com/song?id={song['id']}"

            # 音乐图片（使用postimg的格式）
            # 注意：这里需要用户手动上传图片到postimg
            # 暂时使用原始URL，后续需要替换
            pic_url = song['pic_url']

            writer.writerow([
                song['rank'],
                song['name'],
                song['artist'],
                song['album'],
                pic_url,
                music_link,
                song['play_count']
            ])

    print(f"\n数据已保存到 {filename}")

def generate_markdown(csv_file='netease_music.csv', md_file='my_netease_favorites.md'):
    """从CSV生成Markdown文件"""

    # 读取数据
    songs = []
    with open(csv_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            songs.append(row)

    # 生成Markdown
    with open(md_file, 'w', encoding='utf-8') as f:
        f.write("# 🎵 我的网易云音乐听歌排行\n\n")
        f.write("> ✨ 听歌排行TOP100\n\n")
        f.write("---\n\n")

        # 统计信息
        f.write("## 📊 统计\n\n")
        f.write(f"- 🎵 总数：**{len(songs)}** 首\n\n")
        f.write("---\n\n")

        # 表格
        f.write("## 🎶 听歌排行\n\n")
        f.write("| 音乐图片 | 音乐名 | 歌手 | 专辑 |\n")
        f.write("|:--------:|:------|:-----|:-----|\n")

        for song in songs:
            # 音乐名作为链接
            music_link = song['音乐链接']
            music_name = song['音乐名']

            # 图片（使用postimg格式，需要用户手动上传）
            # 格式：https://i.postimg.cc/L6qf8JbB/排名.png
            pic_url = f"https://i.postimg.cc/L6qf8JbB/{song['排名']}.png"
            pic_md = f"![{song['排名']}]({pic_url})"

            # 转义Markdown特殊字符
            artist = song['歌手'].replace('|', '\\|')
            album = song['专辑'].replace('|', '\\|')

            f.write(f"| {pic_md} | [{music_name}]({music_link}) | {artist} | {album} |\n")

        f.write("\n---\n\n")
        f.write("<div align=\"center\">\n\n")
        f.write("*数据来源：[网易云音乐](https://music.163.com)*\n\n")
        f.write("</div>\n")

    print(f"已生成 {md_file}")

if __name__ == '__main__':
    print("=" * 60)
    print("爬取网易云音乐听歌排行")
    print("=" * 60)

    # 用户ID
    uid = "336199490"

    # 1. 爬取数据
    print(f"\n[1/3] 爬取用户 {uid} 的听歌排行...")
    songs = scrape_netease_music(uid)
    print(f"成功获取 {len(songs)} 首歌曲")

    # 2. 保存CSV
    print("\n[2/3] 保存CSV文件...")
    save_to_csv(songs)

    # 3. 生成Markdown
    print("\n[3/3] 生成Markdown文件...")
    generate_markdown()

    # 4. 下载图片提示
    print("\n" + "=" * 60)
    print("重要提示：")
    print("=" * 60)
    print("1. 请将CSV中的音乐图片手动上传到 https://postimg.cc")
    print("2. 上传后，将图片名改为对应的排名（1.png, 2.png, ...）")
    print("3. 然后将CSV中的音乐图片列替换为postimg的链接")
    print("   格式：https://i.postimg.cc/xxxxxxx/排名.png")
    print("\n或者，您可以修改脚本使用其他图片托管服务。")
