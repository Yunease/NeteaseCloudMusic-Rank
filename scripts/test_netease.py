#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# 设置Chrome选项
chrome_options = Options()
chrome_options.add_argument('--headless')  # 无头模式
chrome_options.add_argument('--no-sandbox')
chrome_options.add_argument('--disable-dev-shm-usage')

# 设置ChromeDriver路径
service = Service('E:/python/Scripts/chromedriver-win64/chromedriver.exe')

try:
    # 创建浏览器实例
    driver = webdriver.Chrome(service=service, options=chrome_options)

    # 访问页面
    url = "https://music.163.com/#/user/songs/rank?id=336199490"
    print(f"正在访问: {url}")
    driver.get(url)

    # 等待页面加载
    time.sleep(5)

    # 切换到iframe（网易云音乐的内容在iframe中）
    try:
        iframe = driver.find_element(By.ID, 'g_iframe')
        driver.switch_to.frame(iframe)
        print("已切换到iframe")
    except:
        print("未找到iframe，继续在主页面查找")

    # 等待内容加载
    time.sleep(3)

    # 获取页面源码
    page_source = driver.page_source
    print(f"\n页面长度: {len(page_source)} 字符")

    # 查找歌曲列表
    try:
        # 尝试查找歌曲列表
        items = driver.find_elements(By.CSS_SELECTOR, '.item, .song-item, tr')
        print(f"找到 {len(items)} 个元素")

        # 打印前几个元素的文本
        for i, item in enumerate(items[:5]):
            print(f"\n元素 {i+1}:")
            print(item.text[:200] if item.text else "(空)")
    except Exception as e:
        print(f"查找元素时出错: {e}")

    # 关闭浏览器
    driver.quit()

except Exception as e:
    print(f"错误: {e}")
