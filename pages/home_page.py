import time

from pages.base_page import BasePage
from utils.logger import  logger


class HomePage(BasePage):


    def quit(self, page):
        """
        当前账号退出登录
        """
        # logger.info("🔄 正在退出登录")
        self.page.locator('.h-full .el-dropdown').get_by_role('button').locator('.el-avatar').click()
        self.page.get_by_role('menuitem').get_by_text('退出系统').click()
        self.page.wait_for_load_state("networkidle")  # 等待网络空闲
        self.page.locator('.el-message-box').get_by_text('确定').click()
        time.sleep(3)
        count = self.page.get_by_text('欢迎登录').count()
        if count:
            logger.info("✅ 已退出账号")
            # 刷新
            self.page.reload()
            self.page.wait_for_load_state("networkidle")
        else:
            error = "🔴 退出账号失败！"
            logger.Error(error)
            raise ValueError(error)

    @BasePage.capture_html_on_call
    def get_in_by_menu(self, first_level_menu: str = None, second_level_menu: str = None, third_level_menu: str = None):
        """
        进入菜单页
        :param first_level_menu: 一级菜单页
        :param second_level_menu: 二级菜单页
        :param third_level_menu: 三级菜单页
        :return:
        """

        # 参数校验：一级菜单为必填项
        if not first_level_menu:
            raise ValueError("一级菜单名称（menu_name）不能为空")

        # 统一等待元素可点击并执行点击的工具方法
        def click_menu(selector, level):
            """点击菜单并等待加载完成"""
            try:
                # 等待元素可见且可交互（超时30秒）
                selector.wait_for(state="visible", timeout=20000)
                selector.click()
                # 等待页面加载稳定
                self.page.wait_for_load_state("networkidle", timeout=10000)
            except Exception as e:
                logger.error(f"点击{level}菜单失败：{str(e)}")
                raise  # 抛出异常，中断流程并提示错误

        # 一级菜单处理
        level1_selector = self.page.get_by_text(first_level_menu).first
        click_menu(level1_selector, "一级")

        # 二级菜单处理（如果存在）
        if second_level_menu:
            level2_selector = self.page.get_by_role("menuitem").get_by_text(second_level_menu)
            click_menu(level2_selector, "二级")

            # 三级菜单处理（如果存在）
            if third_level_menu:
                level3_selector = self.page.get_by_role("menuitem").get_by_text(third_level_menu)
                click_menu(level3_selector, "三级")

        return self

