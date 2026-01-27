from pages.base_page import BasePage
from utils.helpers import date
from utils.logger import logger


class RiskTask(BasePage):
    """
    风险任务-风险管理任务-风险任务界面
    """

    @BasePage.capture_html_on_call
    def add_risk_task(self, auto_name):
        """
        新增风险任务
        """
        # 新增风险任务
        try:
            self.page.locator('.el-card__body .items-center').get_by_text("定期评估").first.click()
            self.page.locator(".el-form-item").filter(has_text='任务名称').locator('.el-input__inner').type(auto_name,
                                                                                                            delay=100)
            self.page.locator(".el-form-item").filter(has_text='背景描述').locator('.el-textarea__inner').type("占位符",
                                                                                                               delay=100)
            self.page.locator(".el-form-item").filter(has_text='任务要求').locator('.el-textarea__inner').type("占位符",
                                                                                                               delay=100)
            self.page.locator(".el-form-item").filter(has_text='完成时限').get_by_role('combobox').type(date, delay=100)
            self.page.get_by_role("button").get_by_text('提交').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【新增风险任务】失败:{str(e)}')
            raise

