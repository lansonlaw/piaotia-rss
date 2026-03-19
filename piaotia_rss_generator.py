#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
飘天文学网 RSS 生成器
为小说页面生成 RSS feed
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime
import xml.etree.ElementTree as ET
from xml.dom import minidom
import os
import sys

def generate_rss(novel_url, output_file=None):
    """
    为飘天文学网的小说页面生成 RSS feed

    Args:
        novel_url: 小说目录页面的 URL
        output_file: 输出的 RSS 文件路径（可选，默认为 novel_rss.xml）
    """
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }

    try:
        # 获取页面内容
        print(f"正在获取页面: {novel_url}")
        response = requests.get(novel_url, headers=headers, timeout=10)

        # 尝试解码
        encodings = ['utf-8', 'gbk', 'gb2312', 'gb18030']
        content = None

        for encoding in encodings:
            try:
                content = response.content.decode(encoding)
                print(f"成功使用编码: {encoding}")
                break
            except:
                continue

        if content is None:
            content = response.text

        # 解析 HTML
        soup = BeautifulSoup(content, 'html.parser')

        # 获取小说信息
        title = soup.title.string if soup.title else "未知小说"
        base_url = novel_url.rsplit('/', 1)[0] + '/'

        # 查找章节列表（在 div class="centent" 中）
        centent_div = soup.find('div', class_='centent')
        if not centent_div:
            print("错误：找不到章节列表容器")
            return None

        # 提取章节链接
        chapters = []
        links = centent_div.find_all('a')

        for link in links:
            href = link.get('href', '')
            text = link.get_text(strip=True)

            # 过滤掉非章节链接
            if text and href and not href.startswith('javascript') and not href.startswith('/'):
                full_url = base_url + href
                chapters.append({
                    'title': text,
                    'url': full_url,
                    'pub_date': datetime.now().strftime('%a, %d %b %Y %H:%M:%S +0800')
                })

        print(f"找到 {len(chapters)} 个章节")

        if not chapters:
            print("警告：没有找到章节")
            return None

        # 创建 RSS XML
        rss = ET.Element('rss', version='2.0')
        channel = ET.SubElement(rss, 'channel')

        # 添加频道信息
        ET.SubElement(channel, 'title').text = title
        ET.SubElement(channel, 'link').text = novel_url
        ET.SubElement(channel, 'description').text = f"{title} - 飘天文学网"
        ET.SubElement(channel, 'language').text = 'zh-cn'
        ET.SubElement(channel, 'lastBuildDate').text = datetime.now().strftime('%a, %d %b %Y %H:%M:%S +0800')

        # 添加章节
        for i, chapter in enumerate(chapters[-50:], 1):  # 只取最新50章
            item = ET.SubElement(channel, 'item')
            ET.SubElement(item, 'title').text = chapter['title']
            ET.SubElement(item, 'link').text = chapter['url']
            ET.SubElement(item, 'pubDate').text = chapter['pub_date']
            ET.SubElement(item, 'description').text = f"点击阅读：{chapter['title']}"

        # 美化 XML
        xml_str = ET.tostring(rss, encoding='unicode')
        dom = minidom.parseString(xml_str)
        pretty_xml = dom.toprettyxml(indent='  ', encoding='utf-8').decode('utf-8')

        # 保存文件
        if output_file is None:
            output_file = 'piaotia_rss.xml'

        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(pretty_xml)

        print(f"✅ RSS feed 已生成: {output_file}")
        print(f"📊 包含最新 {min(50, len(chapters))} 个章节")
        print(f"📖 小说标题: {title}")

        return output_file

    except Exception as e:
        print(f"❌ 错误: {e}")
        import traceback
        traceback.print_exc()
        return None

def batch_generate_from_config(config_file='piaotia_rss_config.json'):
    """
    从配置文件批量生成 RSS feed
    """
    import json

    try:
        with open(config_file, 'r', encoding='utf-8') as f:
            config = json.load(f)

        novels = config.get('novels', [])
        settings = config.get('settings', {})
        max_chapters = settings.get('max_chapters', 50)

        print(f"从配置文件加载 {len(novels)} 本小说")
        print("=" * 60)

        results = []
        for novel in novels:
            name = novel.get('name', '未知')
            url = novel.get('url', '')
            output = novel.get('output', f"{name}_rss.xml")

            print(f"\n处理: {name}")
            print(f"URL: {url}")
            print(f"输出: {output}")

            result = generate_rss(url, output)
            if result:
                results.append((name, result, True))
            else:
                results.append((name, output, False))

        print("\n" + "=" * 60)
        print("批量处理完成:")
        for name, output, success in results:
            status = "✅ 成功" if success else "❌ 失败"
            print(f"{status}: {name} -> {output}")

        return results

    except FileNotFoundError:
        print(f"配置文件不存在: {config_file}")
        print("使用默认模式...")
        return None
    except Exception as e:
        print(f"读取配置文件错误: {e}")
        return None

def main():
    print("=" * 60)
    print("飘天文学网 RSS 生成器 v2.0")
    print("=" * 60)

    # 检查是否有配置文件
    if os.path.exists('piaotia_rss_config.json'):
        print("\n检测到配置文件，使用批量模式...")
        batch_generate_from_config()
        print("\n💡 提示: 编辑 piaotia_rss_config.json 来添加更多小说")
        return

    # 单篇小说模式
    if len(sys.argv) > 1:
        url = sys.argv[1]
    else:
        url = "https://www.piaotia.com/html/10/10138/"  # 默认链接

    if len(sys.argv) > 2:
        output_file = sys.argv[2]
    else:
        output_file = 'piaotia_rss.xml'

    result = generate_rss(url, output_file)

    if result:
        print("\n📖 使用方法:")
        print(f"1. 用 RSS 阅读器打开: {os.path.abspath(result)}")
        print(f"2. 或者用浏览器打开: file://{os.path.abspath(result)}")

        print("\n🔄 定时更新（Windows）:")
        print(f"   在任务计划程序中设置定期运行:")
        print(f"   python {os.path.abspath(__file__)} {url} {output_file}")

        print("\n📝 配置文件模式:")
        print("   创建 piaotia_rss_config.json 配置文件")
        print("   可以同时处理多本小说")

        print("\n🔗 添加其他小说:")
        print(f"   python {os.path.abspath(__file__)} <小说URL> <输出文件名>")

if __name__ == '__main__':
    main()