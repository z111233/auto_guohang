from utils.logger import get_logger
from utils.logger import logger



class BasePage:
    def __init__(self, page):
        self.page = page

    def open(self, url: str):
        """打开指定 URL"""
        self.page.goto(url, timeout=60000, wait_until="networkidle")

    def fill(self, selector: str, text: str):
        """通过 CSS/XPath 等选择器填充文本"""
        self.page.locator(selector).fill(text)

    def click(self, selector: str):
        """通过 CSS/XPath 选择器点击元素"""
        self.page.locator(selector).click()

    def click_by_text(self, role: str, name: str = None):
        """基于 text 定位并点击"""
        if name:
            self.page.get_by_text(role, name=name).click()
        else:
            self.page.get_by_text(role).click()

    def click_by_role(self, role: str, name: str = None):
        """基于 role 定位并点击"""
        if name:
            self.page.get_by_role(role, name=name).click()
        else:
            self.page.get_by_role(role).click()

    def wait_for_url(self, url: str, timeout: int = 30000) -> None:
        """
        等待页面 URL 包含指定路径
        :param url: 期望的 URL 片段（可以是完整 URL 或路径）
        :param timeout: 超时时间（毫秒）
        """
        logger.info(f"⏳ 等待页面跳转")
        self.page.wait_for_url(f"**{url}**", timeout=timeout)
