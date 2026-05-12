# 🎵 数据爬虫工具集

> 爬取各类网站数据，生成Markdown文件的工具集合

---

## 📁 项目结构

```
.
├── data/                    # 数据文件
│   ├── bgm_anime_list.csv
│   ├── bgm_book_list_8plus.csv
│   ├── bgm_book_list_8plus_merged.csv
│   ├── bgm_game_list_8plus.csv
│   ├── netease_music.csv
│   └── netease_music_final.csv
├── scripts/                 # Python脚本
│   ├── bgm_scraper.py
│   ├── bgm_book_scraper.py
│   ├── filter_top_anime.py
│   ├── filter_collections.py
│   ├── generate_book_md.py
│   ├── generate_merged_book_md.py
│   ├── merge_book_lists.py
│   ├── scrape_merge_game.py
│   ├── scrape_netease.py
│   ├── download_netease_images.py
│   ├── update_links.py
│   └── test_netease.py
└── docs/                    # 文档和Markdown文件
    ├── README.md
    ├── my_book_favorites.md
    ├── my_book_favorites_merged.md
    ├── my_game_favorites.md
    ├── my_netease_favorites.md
    ├── my_netease_favorites_final.md
    ├── 网易云音乐爬取指南.md
    └── 博客文章.md
```

---

## 🚀 功能模块

### 1. Bangumi动画爬虫

爬取Bangumi动画收藏列表，生成Markdown文件

```bash
python scripts/bgm_scraper.py
```

### 2. Bangumi书籍爬虫

爬取Bangumi书籍收藏列表，支持合并多个用户数据

```bash
python scripts/bgm_book_scraper.py
python scripts/merge_book_lists.py
```

### 3. Bangumi游戏爬虫

爬取Bangumi游戏收藏列表，支持合并多个用户数据

```bash
python scripts/scrape_merge_game.py
```

### 4. 网易云音乐爬虫

爬取网易云音乐听歌排行，生成带有封面图片的Markdown文件

```bash
python scripts/scrape_netease.py
```

---

## 📦 依赖安装

```bash
pip install requests beautifulsoup4
```

---

## 📖 使用说明

详细使用说明请查看 `docs/` 目录下的文档：

- `网易云音乐爬取指南.md` - 网易云音乐爬虫详细指南
- `博客文章.md` - 项目介绍博客文章

---

## 📊 数据格式

### CSV文件

所有CSV文件使用 `utf-8-sig` 编码，包含以下字段：

- 排名/序号
- 名称
- 评分/分数
- 短评/评论
- 图片链接
- 详情链接

### Markdown文件

所有Markdown文件使用 `utf-8` 编码，包含：

- 统计信息
- 表格展示
- 图片和链接

---

## ⚠️ 注意事项

1. **API限制** - 频繁请求可能会被限制，建议添加延时
2. **图片处理** - 图片URL有时效性，建议下载后上传到图床
3. **编码问题** - CSV文件使用 `utf-8-sig` 编码
4. **特殊字符** - Markdown中的 `|` 需要转义为 `\|`

---

## 📄 许可证

MIT License

---

## 🙏 致谢

- [Bangumi 番组计划](https://bgm.tv)
- [网易云音乐](https://music.163.com)
- [Postimg](https://postimg.cc)
