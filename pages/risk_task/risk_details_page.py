
from pages.base_page import BasePage
from utils.logger import logger


class RiskDetailsPage(BasePage):
    """
        风险任务-风险管理任务-任务详情页
    """

    @BasePage.capture_html_on_call
    def identify_hazards(self):
        """
        识别危险源
        :return:
        """
        try:
            self.page.get_by_role('button').get_by_text('识别危险源').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【识别危险源】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def submit_to_manager(self, auto_name):
        """
        提交风险经理
        """
        try:
            self.page.get_by_text('提交审批').click()
            self.page.get_by_role('button').get_by_text('确定', exact=True).click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【提交风险经理审批】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def pass_the_measure_approval(self, auto_name):
        """
        制定措施审批流程通过
        auto_name: 危险源名称   例如：自动化测试_2025-10-27_50
        """
        try:
            self.page.locator('.el-card__body .tab-btn').get_by_text('待审批').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-table__row").get_by_role('button').get_by_text('审批').nth(-1).click()
            self.page.wait_for_load_state("networkidle")  # 等待网络空闲
            self.page.locator(".el-card__body .relative").filter(has_text=auto_name).locator('.el-checkbox__input').click()
            self.page.locator('[type="button"]').get_by_text('批量审批').click()
            self.page.wait_for_load_state("networkidle")  # 等待网络空闲
            self.page.get_by_role('radiogroup').get_by_text('通过', exact=True).click()
            self.page.locator(".el-form-item").filter(has_text='审批意见').locator('.el-textarea__inner').type("占位符",delay=100)
            self.page.get_by_role('dialog').locator('[type="button"]').get_by_text('确认').click()
        except Exception as e:
            logger.error(f'❌【制定措施审批】失败:{str(e)}')
            raise


