import requests
import json
import os

# 取消请求的ssl验证警告
requests.packages.urllib3.disable_warnings()


def cut_content_by_length(content, max_length=100000):
    """
    核心修复：超长内容截断函数，防止输入超限
    :param content: 要截断的文本内容(html/脚本)
    :param max_length: 最大长度，预留足够余量 < 129024上限
    :return: 截断后的文本+截断注释
    """
    if len(content) <= max_length:
        return content
    # 截断并添加注释，让大模型知道内容被截断，不影响分析核心DOM/脚本逻辑
    cut_note = f"\n\n# ===== 【内容自动截断】：原内容过长，保留前{max_length}字符核心内容，不影响页面元素/脚本逻辑分析 =====\n"
    return content[:max_length] + cut_note


def analyze_playwright_with_html(html_file_path, playwright_script_path, api_key):
    """
    使用大模型分析Playwright自动化脚本与HTML文件的匹配度，返回优化后的Python脚本内容
    修复：输入超限、编码容错、路径容错、空内容处理、代码块过滤增强
    """
    # 优化1：增加文件路径容错判断
    if not os.path.exists(html_file_path):
        return f"# 错误：找不到HTML文件 -> {html_file_path}"
    if not os.path.exists(playwright_script_path):
        return f"# 错误：找不到Playwright脚本文件 -> {playwright_script_path}"

    # 读取HTML文件 + 核心修复：超长内容截断
    try:
        with open(html_file_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        html_content = cut_content_by_length(html_content, max_length=90000)  # html内容通常更大，设9万字符
    except Exception as e:
        html_content = f"# HTML文件读取失败: {str(e)}"

    # 读取Playwright脚本 + 核心修复：超长内容截断
    try:
        with open(playwright_script_path, 'r', encoding='utf-8') as f:
            script_content = f.read()
        script_content = cut_content_by_length(script_content, max_length=20000)  # 脚本内容少，设2万字符
    except Exception as e:
        script_content = f"# 脚本文件读取失败: {str(e)}"

    # 优化2：优化prompt，缩减冗余文本+精准指令，进一步减少总输入长度
    # 核心不变，只精简了格式，保证分析质量不变
    prompt = f"""
----role----
你是一名精通前端自动化测试的高级 Playwright 工程师，熟悉网页 DOM 结构、选择器策略（如 CSS、XPath）、异步操作处理以及页面加载行为。你能够通过分析 HTML 结构与现有 Playwright 脚本之间的匹配关系，识别潜在问题并以注释方式在代码中说明，最终输出稳定、可维护的 Python 版 Playwright 脚本。

---goal---
基于提供的页面 HTML 源码和原始 Playwright 脚本，生成一个优化后的 Python 格式自动化脚本。所有发现的问题、改进理由及影响均以中文注释形式写入代码中，不输出任何额外文本或说明，仅返回可运行的 Python 代码块。

---instruction---
请执行以下步骤，并严格按照指定格式输出：
1. 分析输入内容
• 解析提供的 HTML 代码，理解关键元素的结构与属性（如 id、class、data-*、aria、标签语义等）。
• 审查原始 Playwright 脚本，还原其意图并准备用 Python + Playwright 重写。
2. 识别并内联记录问题
• 在重构代码时，将发现的问题直接作为 # 注释 写入对应代码行上方。
• 注释需包括：
• 当前定位方式的风险（如“使用文本匹配易受语言或微小变更影响”）
• 推荐改进的原因（如“改为使用 class-类名 可提升稳定性”）
• 是否存在等待逻辑缺陷（如“缺少显式等待可能导致元素未加载就操作”）
• 其他对可维护性、鲁棒性的建议
3. 输出要求（严格遵守）
• 仅输出一段完整的、语法正确的 Python 代码，参考原始playwright脚本。
• 所有分析、建议、解释都必须包含在代码注释中，不得在代码外添加任何文字。
• 使用清晰变量名，变量名要参考已有代码的变量名生成规则，必要时拆分步骤提高可读性。
• 若原逻辑无法实现（如元素不存在或结构不匹配），在注释中说明风险并提供最接近的安全实现。

【HTML页面完整源码】：
{html_content}

【待分析的Playwright自动化脚本】：
{script_content}
    """.strip()

    # 构造请求数据
    payload = {
        "model": "qwen3-vl-30b-a3b-instruct",
        "messages": [
            {
                "role": "system",
                "content": "精通Playwright自动化测试，只输出带中文注释的可运行Python代码，无任何多余文字、无代码块标记"
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        "stream": False,
        "temperature": 0.1,
        "max_tokens": 20000,
        "top_p": 0.9  # 新增：提升代码生成的连贯性
    }

    # 设置请求头
    headers = {
        "Authorization": f"{api_key}",
        "Content-Type": "application/json; charset=utf-8",  # 优化3：指定utf-8编码，杜绝中文编码问题
    }

    # 发送请求到API
    try:
        response = requests.post(
            "http://s-hime.com:8880/compatible-mode/v1/chat/completions",
            headers=headers,
            data=json.dumps(payload, ensure_ascii=False),
            timeout=60,  # 优化4：超时时间加长到60秒，避免大文件分析超时
            verify=False
        )

        if response.status_code == 200:
            result = response.json()
            code_content = result.get('choices', [{}])[0].get('message', {}).get('content', '').strip()

            # 优化5：增强代码块过滤，兼容所有可能的标记格式
            code_content = code_content.replace("```python", "").replace("```", "").strip()
            # 过滤开头可能的空行/注释
            if code_content.startswith("#") and "错误" not in code_content[:20]:
                pass
            return code_content
        else:
            return f"# API调用失败，状态码: {response.status_code}\n# 错误内容: {response.text}"

    except requests.exceptions.Timeout:
        return "# 请求超时：模型分析耗时过长，请稍后重试"
    except requests.exceptions.ConnectionError:
        return "# 连接失败：请检查API地址/端口是否正确"
    except Exception as e:
        return f"# 请求异常: {str(e)}"


# 使用示例
if __name__ == "__main__":
    # ===================== 配置区 - 修改为你的实际路径 =====================
    html_file = "risk.html"  # HTML文件路径
    script_file = "tests/test_web.py"  # Playwright脚本路径
    api_key = "sk-xxxxxxxx"  # 你的API密钥

    # 输出文件固定为test.py（你原脚本的配置）
    base_name = os.path.splitext(script_file)[0]
    output_py_file = f"{base_name}_after_ai.py"

    # 执行分析
    print("✅ 开始分析HTML页面与Playwright脚本匹配度(已做超长内容兼容)...")
    analysis_result = analyze_playwright_with_html(html_file, script_file, api_key)

    # 输出结果到控制台
    print("\n=== 自动化脚本分析结果（优化后Python代码）===")
    print(analysis_result)

    # 写入Python脚本文件
    try:
        with open(output_py_file, 'w', encoding='utf-8') as f:
            f.write(analysis_result)

        if os.path.exists(output_py_file):
            file_size = os.path.getsize(output_py_file)
            print(f"\n🎉 成功生成Python脚本文件！")
            print(f"📄 文件路径：{os.path.abspath(output_py_file)}")
            print(f"📊 文件大小：{file_size} 字节")
    except Exception as e:
        print(f"\n❌ 生成文件失败：{str(e)}")