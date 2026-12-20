import requests
import random
import time
import re
import datetime

# ==============================================
# 爬虫 1
# ==============================================
def crawl1():
    try:
        user_agent_list = [
            'Mozilla/5.0 (Windows NT 11.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.5195.127 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7); rv:120.0) Gecko/20100101 Firefox/120.0',
        ]
        url = "https://github.com/WLget/V2Ray_configs_64"
        headers = {'User-Agent': random.choice(user_agent_list)}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        page_source = response.text
        keyword_start = 'v2ray免费节点订阅'
        keyword_end = 'Clash免费节点订阅'
        start_index = page_source.find(keyword_start)
        if start_index == -1:
            return "1：未找到内容"
        end_index = page_source.find(keyword_end, start_index)
        if end_index == -1:
            return "1：未找到结束标识"
        text = page_source[start_index:end_index + len(keyword_end)]
        start = text.find('http')
        end = text.find('\\', start)
        if start != -1 and end != -1:
            return text[start:end]
        return "1：未提取到有效链接"
    except Exception as e:
        return f"1异常：{str(e)}"

# ==============================================
# 爬虫 2
# ==============================================
def crawl2():
    try:
        user_agent_list = [
            'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        ]
        url = 'https://raw.githubusercontent.com/abshare3/abshare3.github.io/main/README.md'
        headers = {'User-Agent': random.choice(user_agent_list)}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        page_source = response.text

        # 调试输出，看原始md内容
        print("====crawl2 raw content preview====")
        print(page_source[:4000])

        # 使用片段关键词，不使用完整长句，规避中间换行\n打断匹配
        keyword_start = 'Clash Meta for Android 通用）'
        keyword_end = '哪个 Clash 客户端'

        start_index = page_source.find(keyword_start)
        if start_index == -1:
            return f"未找到起始标识:{keyword_start}"
        end_index = page_source.find(keyword_end, start_index)
        if end_index == -1:
            return f"未找到结束标识:{keyword_end}"

        # 截取两段标识之间全部内容，里面会混杂换行
        text = page_source[start_index:end_index]
        print("====截取中间区域====")
        print(text)

        # 正则提取https链接，匹配直到空格、括号、引号结束
        match = re.search(r'https://[^\s\)\"\']+', text)
        if match:
            return match.group()
        return "未提取到有效链接"
    except Exception as e:
        return f"crawl2异常：{str(e)}"


# ==============================================
# GitHub 复制按钮
# ==============================================
def copy_btn(text):
    if "未" in text or "异常" in text:
        return f"`{text}`"
    return f"```copy\n{text}\n```"

# ==============================================
# 生成 README
# ==============================================
if __name__ == "__main__":
    data1 = crawl1()
    data2 = crawl2()

    print("==== result1 ====")
    print(data1)
    print("==== result2 ====")
    print(data2)

    data1_btn = copy_btn(data1)
    data2_btn = copy_btn(data2)

    now = datetime.datetime.utcnow() + datetime.timedelta(hours=8)
    update_time = now.strftime("%Y-%m-%d %H:%M:%S")

    content = f"""# 自动更新订阅

## 长node更新
{data1_btn}

## 短node更新
{data2_btn}

---
⏱ 更新时间：{update_time}（东八区）
"""

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(content.strip())
