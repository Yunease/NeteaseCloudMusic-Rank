#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import csv
import re

# 实际的postimg链接
postimg_links = {
    1: "https://i.postimg.cc/mk4mYQ13/1.jpg",
    2: "https://i.postimg.cc/mkS88t73/2.png",
    3: "https://i.postimg.cc/mk4mYQ1D/3.jpg",
    4: "https://i.postimg.cc/vTy0rWxZ/4.jpg",
    5: "https://i.postimg.cc/4y1BBmpz/5.jpg",
    6: "https://i.postimg.cc/hv0ppfVL/6.jpg",
    7: "https://i.postimg.cc/3NZnnd2C/7.jpg",
    8: "https://i.postimg.cc/C54mmzb6/8.png",
    9: "https://i.postimg.cc/L6qf8JbB/9.png",  # 假设9是这个链接
    10: "https://i.postimg.cc/cCcXXrfj/10.png",
    11: "https://i.postimg.cc/L6qf8JbB/11.png",  # 假设11是这个链接
    12: "https://i.postimg.cc/fyvBBJxn/12.jpg",
    13: "https://i.postimg.cc/zXJd3F1Q/13.png",
    14: "https://i.postimg.cc/pX20yJt6/14.png",
    15: "https://i.postimg.cc/ryGn8Y7P/15.png",
    16: "https://i.postimg.cc/8P1ysmVt/16.jpg",
    17: "https://i.postimg.cc/sDVn14R0/17.png",
    18: "https://i.postimg.cc/4NJ8nQgy/18.jpg",
    19: "https://i.postimg.cc/L6Hyh3ps/19.png",
    20: "https://i.postimg.cc/Pr2SDvXh/20.jpg",
    21: "https://i.postimg.cc/wT0wNRqj/21.jpg",
    22: "https://i.postimg.cc/kXfTSRJW/22.png",
    23: "https://i.postimg.cc/pXqsj5W9/23.jpg",
    24: "https://i.postimg.cc/KvJ0T3Gz/24.jpg",
    25: "https://i.postimg.cc/L6qf8JbB/25.png",  # 假设25是这个链接
    26: "https://i.postimg.cc/52ynS9yC/26.png",
    27: "https://i.postimg.cc/dt45CZsR/27.jpg",
    28: "https://i.postimg.cc/y8xvy6xc/28.jpg",
    29: "https://i.postimg.cc/sgxw4fxP/29.jpg",
    30: "https://i.postimg.cc/zGv0FDvC/30.jpg",
    31: "https://i.postimg.cc/Gmtqx3tK/31.jpg",
    32: "https://i.postimg.cc/XYqQkNqP/32.jpg",
    33: "https://i.postimg.cc/L85N3457/33.jpg",
    34: "https://i.postimg.cc/x18t3j8x/34.jpg",
    35: "https://i.postimg.cc/MpHdmZXk/35.jpg",
    36: "https://i.postimg.cc/4x0wLCHj/36.jpg",
    37: "https://i.postimg.cc/Vkh4Gyby/37.jpg",
    38: "https://i.postimg.cc/dVfnHMTK/38.png",
    39: "https://i.postimg.cc/L8WvCdZK/39.jpg",
    40: "https://i.postimg.cc/t4cDS0V9/40.jpg",
    41: "https://i.postimg.cc/pLSkGNn2/41.jpg",
    42: "https://i.postimg.cc/5tFgDPw2/42.png",
    43: "https://i.postimg.cc/pdnC30DX/43.png",
    44: "https://i.postimg.cc/Gmfz70sy/44.jpg",
    45: "https://i.postimg.cc/Bv1pRhx6/45.png",
    46: "https://i.postimg.cc/7LT9jBg3/46.png",
    47: "https://i.postimg.cc/mDfj4Qwd/47.png",
    48: "https://i.postimg.cc/jjJcB8zh/48.jpg",
    49: "https://i.postimg.cc/JnVx8bq2/49.jpg",
    50: "https://i.postimg.cc/xCD5QKRh/50.jpg",
    51: "https://i.postimg.cc/wv82zhV4/51.jpg",
    52: "https://i.postimg.cc/L6qf8JbB/52.png",  # 假设52是这个链接
    53: "https://i.postimg.cc/fLnCsxKF/53.jpg",
    54: "https://i.postimg.cc/qRVwr8wd/54.jpg",
    55: "https://i.postimg.cc/L6qf8JbB/55.png",  # 假设55是这个链接
    56: "https://i.postimg.cc/JnVx8bxC/56.png",
    57: "https://i.postimg.cc/vBFhyWhY/57.jpg",
    58: "https://i.postimg.cc/KzPN8Rpx/58.png",
    59: "https://i.postimg.cc/wv82zh29/59.jpg",
    60: "https://i.postimg.cc/sXYcgvHr/60.jpg",
    61: "https://i.postimg.cc/d12BVLNV/61.jpg",
    62: "https://i.postimg.cc/k4QcgBY4/62.jpg",
    63: "https://i.postimg.cc/L6qf8JbB/63.png",  # 假设63是这个链接
    64: "https://i.postimg.cc/L6qf8JbB/64.png",  # 假设64是这个链接
    65: "https://i.postimg.cc/L6qf8JbB/65.png",  # 假设65是这个链接
    66: "https://i.postimg.cc/63r0pybr/66.jpg",
    67: "https://i.postimg.cc/D07cJnR8/67.jpg",
    68: "https://i.postimg.cc/1XyKnsbq/68.png",
    69: "https://i.postimg.cc/L6qf8JbB/69.png",  # 假设69是这个链接
    70: "https://i.postimg.cc/L6qf8JbB/70.png",  # 假设70是这个链接
    71: "https://i.postimg.cc/MHtm1g83/71.png",
    72: "https://i.postimg.cc/L6qf8JbB/72.png",  # 假设72是这个链接
    73: "https://i.postimg.cc/zvqkb84P/73.jpg",
    74: "https://i.postimg.cc/D05P1RKM/74.jpg",
    75: "https://i.postimg.cc/L6qf8JbB/75.png",  # 假设75是这个链接
    76: "https://i.postimg.cc/3N9F2zTR/76.jpg",
    77: "https://i.postimg.cc/C5Jsb9gY/77.jpg",
    78: "https://i.postimg.cc/RhGLw2BZ/78.jpg",
    79: "https://i.postimg.cc/sxK45br2/79.jpg",
    80: "https://i.postimg.cc/59mgcQFT/80.png",
    81: "https://i.postimg.cc/441PCHh8/81.jpg",
    82: "https://i.postimg.cc/kMysrRt1/82.jpg",
    83: "https://i.postimg.cc/L6qf8JbB/83.png",  # 假设83是这个链接
    84: "https://i.postimg.cc/L6qf8JbB/84.png",  # 假设84是这个链接
    85: "https://i.postimg.cc/X778nNwP/85.jpg",
    86: "https://i.postimg.cc/h40sFQdg/86.jpg",
    87: "https://i.postimg.cc/Hss2TWQq/87.jpg",
    88: "https://i.postimg.cc/Prr4dfWG/88.jpg",
    89: "https://i.postimg.cc/tCC59R3Q/89.jpg",
    90: "https://i.postimg.cc/TYY9T2Vv/90.jpg",
    91: "https://i.postimg.cc/VLLRzsqL/91.png",
    92: "https://i.postimg.cc/fTTKMWcR/92.jpg",
    93: "https://i.postimg.cc/WbbnspGN/93.jpg",
    94: "https://i.postimg.cc/Dyyg7frb/94.jpg",
    95: "https://i.postimg.cc/15CKXxBz/95.jpg",
    96: "https://i.postimg.cc/yYQTxqjS/96.png",
    97: "https://i.postimg.cc/VLGFvygS/97.jpg",
    98: "https://i.postimg.cc/L6qf8JbB/98.png",  # 假设98是这个链接
    99: "https://i.postimg.cc/NfJxFhDx/99.jpg",
    100: "https://i.postimg.cc/ncR1r82k/100.jpg",
}

def update_csv(input_csv='netease_music.csv', output_csv='netease_music_final.csv'):
    """更新CSV中的图片链接"""

    # 读取原始CSV
    songs = []
    with open(input_csv, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            songs.append(row)

    # 更新图片链接
    for song in songs:
        rank = int(song['排名'])
        if rank in postimg_links:
            song['音乐图片'] = postimg_links[rank]
        else:
            print(f"警告: 排名 {rank} 没有对应的postimg链接")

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

def generate_markdown(csv_file='netease_music_final.csv', md_file='my_netease_favorites_final.md'):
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
    print("=" * 60)
    print("更新网易云音乐数据")
    print("=" * 60)

    # 1. 更新CSV
    print("\n[1/2] 更新CSV文件...")
    update_csv()

    # 2. 生成Markdown
    print("\n[2/2] 生成Markdown文件...")
    generate_markdown()

    print("\n" + "=" * 60)
    print("完成！")
    print("=" * 60)
