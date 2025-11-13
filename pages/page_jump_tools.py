"""
页面跳转方法
"""
from pages.base_page import BasePage
from utils.logger import logger

class PageJumpTools():
    """
    页面跳转方法
    """
    @classmethod
    def init(cls, page):
        cls.page = page


    @classmethod
    def jump_to_detail_page(cls, auto_name , button : str = None  ):
        """
        点击数据操作进入详情页
        :param page:
        :param auto_name: 数据名称
        :param button: 操作按钮 如 ： 操作  处理
        :return:
        """
        if button is None:
            error='未点击任何按钮'
            logger.error(error)
            raise ValueError(error)
        cls.page.locator(".el-table__row").filter(has_text=auto_name).get_by_role('button').get_by_text(button, exact=True).click()
        cls.page.wait_for_load_state("networkidle")  # 等待网络空闲



    @classmethod
    def jump_to_step_pages(cls, step : str = None):
        """
        点击步骤页进入相关步骤页面
        :param page:
        :param step:
        :return:
        """
        if step is None:
            error='未点击任何按钮'
            logger.error(error)
            raise ValueError(error)
        cls.page.locator('.stepblock').get_by_text(step).click()
        cls.page.wait_for_load_state("networkidle")



    @classmethod
    def jump_to_implementation_verification_page(cls, auto_name : str):
        """
        跳到落实验证页面 ps:现在是单独方法，待更新
        :return:
        """
        cls.page.locator('.el-card__body .tab-btn').get_by_text('落实与验证').click()
        cls.page.locator('[class*="flex"][class*="flex-col"]').filter(has_text=auto_name).locator('.stepblock').get_by_text('落实验证').click()
        cls.page.wait_for_load_state("networkidle")  # 等待网络

