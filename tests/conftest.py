# conftest.py
import sys

import pytest
from playwright.sync_api import sync_playwright
from utils.helpers import config
from utils.logger import logger
import os
import time



# conftest.py（部分增强）
@pytest.fixture(scope="session")
def browser():
    """启动浏览器（session 级别复用）"""
    with sync_playwright() as p:
        browser_type = p[config["browser"]["browser_type"]]
        browser_instance = browser_type.launch(
            headless=config["browser"]["headless"],
            slow_mo=config["browser"]["slow_mo"],
        )

        yield browser_instance
        browser_instance.close()
'''
@pytest.fixture(scope="session")
def browser():
    """启动浏览器（session 级别复用）"""
    with sync_playwright() as p:
        browser_instance = p.chromium.launch(
            headless=config["browser"]["headless"],
            slow_mo=config["browser"]["slow_mo"],
        )
        yield browser_instance
        browser_instance.close()
'''

@pytest.fixture(scope="function")
def page(browser):
    """每个测试获得一个新页面，测试结束自动清理"""
    context = browser.new_context()
    page = context.new_page()

    # 设置屏幕大小
    viewport_config = config.get('viewport', {})
    page.set_viewport_size({
        'width': viewport_config.get('width', 1707),
        'height': viewport_config.get('height', 1080)
    })

    yield page
    # 测试结束后清理
    page.close()
    context.close()

@pytest.fixture(scope="session")
def shared_test_data():
    print("✅ shared_test_data fixture 已加载")  # 控制台会打印"""用于在测试函数间共享数据"""
    return {}


# pytest hook: 保存测试阶段的执行结果
@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call":
        setattr(item, "rep_call", report)


@pytest.fixture(scope="function", autouse=True)  # 👈 autouse 但不返回值！
def screenshot_on_fail(request, page):
    """
    自动失败截图（不返回值，不注入参数）
    """
    yield  # 👈 什么都不返回

    # 检查测试是否失败
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        ts = time.strftime("%Y%m%d_%H%M%S")
        main_script_path = request.node.fspath.strpath
        # screenshot_dir = main_script_path + "/logs/screenshots"
        screenshot_dir = os.path.join(os.path.dirname(main_script_path), 'logs','screenshots')
        os.makedirs(screenshot_dir, exist_ok=True)

        # 清理文件名
        test_name = request.node.name.replace("::", "_").replace("/", "_")
        path = os.path.join(screenshot_dir, f"fail_{test_name}_{ts}.png")

        try:
            page.screenshot(path=path, full_page=True)
            logger.error(f"📸 测试失败截图已保存: {path}")
        except Exception as e:
            logger.error(f"截图失败: {e}")
"""import pytest
from playwright.sync_api import sync_playwright
from utils.helpers import load_config
from utils.logger import get_logger
import os
import time

config = load_config()
logger = get_logger()

@pytest.fixture(scope="session")
def browser_context():
    管理浏览器上下文
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=config["browser"]["headless"],
            slow_mo=config["browser"]["slow_mo"],
        )
        context = browser.new_context()
        yield context
        browser.close()


@pytest.fixture(autouse=True)
def screenshot_on_fail(request, browser_context):
    当测试失败时自动截图
    page = browser_context.new_page()
    yield page
    # teardown 阶段检查结果
    if hasattr(request.node, "rep_call") and request.node.rep_call.outcome == "failed":
        ts = time.strftime("%Y%m%d_%H%M%S")
        os.makedirs("logs", exist_ok=True)  # 确保目录存在
        path = os.path.join("logs", f"fail_{request.node.name}_{ts}.png")
        page.screenshot(path=path)
        logger.error(f"测试失败，已截图保存：{path}")
    page.close()


# pytest hook: 保存测试阶段的执行结果(report)
@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    # 执行所有其他 hook，返回 report 对象
    outcome = yield
    report = outcome.get_result()
    # 我们只关心 call 阶段（即测试函数本身）
    if report.when == "call":
        setattr(item, "rep_call", report)
"""