#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import requests
import csv
import os
import re

def download_images(csv_file='netease_music.csv', output_dir='netease_images'):
    """下载所有歌曲的封面图片"""

    # 创建输出目录
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # 读取CSV
    songs = []
    with open(csv_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            songs.append(row)

    print(f"开始下载 {len(songs)} 张图片...")

    # 下载图片
    for song in songs:
        rank = song['排名']
        pic_url = song['音乐图片']

        if not pic_url:
            print(f"  {rank}. 无图片URL，跳过")
            continue

        # 文件名：排名.png
        filename = os.path.join(output_dir, f"{rank}.png")

        try:
            response = requests.get(pic_url, timeout=30)
            response.raise_for_status()

            with open(filename, 'wb') as f:
                f.write(response.content)

            print(f"  {rank}. 已下载: {filename}")

        except Exception as e:
            print(f"  {rank}. 下载失败: {e}")

    print(f"\n图片已保存到 {output_dir} 目录")
    print("\n下一步：")
    print("1. 将图片上传到 https://postimg.cc")
    print("2. 上传后，将图片名改为对应的排名（1.png, 2.png, ...）")
    print("3. 然后运行 update_csv_with_postimg.py 更新CSV中的图片链接")

def update_csv_with_postimg(csv_file='netease_music.csv', output_csv='netease_music_final.csv'):
    """更新CSV中的图片链接为postimg格式"""

    # 读取原始CSV
    songs = []
    with open(csv_file, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            songs.append(row)

    # 更新图片链接
    for song in songs:
        rank = song['排名']
        # 使用postimg格式：https://i.postimg.cc/L6qf8JbB/排名.png
        song['音乐图片'] = f"https://i.postimg.cc/L6qf8JbB/{rank}.png"

    # 保存更新后的CSV
    with open(output_csv, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.writer(f)
        writer.writerow(['排名', '音乐名', '歌手', '专辑', '音乐图片', '音乐链接', '播放次数'])

        for song in songs:
            writer.writerow([
                song['排名'],
                song['音乐名'],
                song['歌手'],
                song['专辑'],
                song['音乐图片'],
                song['音乐链接'],
                song['播放次数']
            ])

    print(f"已更新CSV文件: {output_csv}")

def generate_final_markdown(csv_file='netease_music_final.csv', md_file='my_netease_favorites_final.md'):
    """从更新后的CSV生成最终的Markdown文件"""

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

            # 图片（使用postimg格式）
            pic_url = song['音乐图片']
            pic_md = f"![{song['排名']}]({pic_url})"

            # 转义Markdown特殊字符
            artist = song['歌手'].replace('|', '\\|')
            album = song['专辑'].replace('|', '\\|')

            f.write(f"| {pic_md} | [{music_name}]({music_link}) | {artist} | {album} |\n")

        f.write("\n---\n\n")
        f.write("<div align=\"center\">\n\n")
        f.write("*数据来源：[网易云音乐](https://music.163.com)*\n\n")
        f.write("</div>\n")

    print(f"已生成最终的Markdown文件: {md_file}")

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("用法:")
        print("  python download_netease_images.py download   # 下载图片")
        print("  python download_netease_images.py update     # 更新CSV为postimg链接")
        print("  python download_netease_images.py generate   # 生成最终的Markdown")
        print("\n完整流程:")
        print("1. python download_netease_images.py download")
        print("2. 将 netease_images 目录中的图片上传到 https://postimg.cc")
        print("3. python download_netease_images.py update")
        print("4. python download_netease_images.py generate")
    else:
        action = sys.argv[1]

        if action == 'download':
            download_images()
        elif action == 'update':
            update_csv_with_postimg()
        elif action == 'generate':
            generate_final_markdown()
        else:
            print(f"未知操作: {action}")
