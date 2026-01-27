from pages.base_page import BasePage
from utils.helpers import date, config
from utils.logger import logger


class DialogPage(BasePage):

    @BasePage.capture_html_on_call
    def input_the_implementation_status(self):
        """
        填写落实情况
        """
        try:
            self.page.locator('.el-table__body .el-table__row .el-button').get_by_text('填写落实情况').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-drawer__body .el-form-item").filter(has_text='措施落实情况').locator(
                '.el-textarea__inner').type('占位符', delay=100)
            self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交验证').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【填写落实情况】步骤成功")
        except Exception as e:
            logger.error(f'❌【填写落实情况】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def implementation_verification_risk(self):
        """
        落实验证步骤操作
        """
        try:
            self.page.locator('.el-table__body .el-table__row .el-button').get_by_text('录入验证结果').click()
            self.page.wait_for_load_state("networkidle")  # 等待网络
            self.page.get_by_role('radiogroup').get_by_text('验证通过').click()
            self.page.locator(".el-form-item").filter(has_text='验证日期').get_by_role('combobox').type(date, delay=100)
            self.page.locator(".el-drawer__body .el-form-item").filter(has_text='效果评价').locator(
                '.el-textarea__inner').type('占位符', delay=100)
            self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交验证结果').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【落实验证】提交验证结果成功")
        except Exception as e:
            logger.error(f'❌【录入验证结果】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def update_measures(self):
        """
        更新措施
        """
        try:
            # 加载等待数据更新完成
            self.page.locator('.el-button').get_by_text('差异对比').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator('[placeholder="请输入手册依据"]').type('测试占位符', delay=100)
            self.page.locator('[placeholder="请输入章节条款"]').type('测试占位符', delay=100)
            self.page.locator('.dialog-footer').get_by_text('提交', exact=True).first.click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【措施更新】成功")
        except Exception as e:
            logger.error(f'❌【措施更新】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def measure_approval(self, auto_name):
        """
        审批措施
        :param auto_name:自动化名称   approval : 审批方式 如：审批 下发协同审批
        """
        try:
            self.page.locator(".el-drawer__body .border").filter(has_text=auto_name).locator('.el-checkbox').click()
            self.page.locator('.el-drawer__footer').get_by_role("button").get_by_text('审批').click()
            self.page.wait_for_load_state("networkidle")
            self.page.get_by_role('dialog').locator('[placeholder="请输入审批意见"]').type('占位符', delay=100)
            self.page.get_by_role('dialog').get_by_text('确认').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【审批制定措施】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def implementation_of_measures(self, process_report=False):
        """
        措施落实
        参数
            process_report: 是否填写进度汇报
        """
        try:
            # 填写进度汇报
            if process_report:
                self.page.locator('.container .tab-btn').get_by_text('进度汇报').click()
                self.page.wait_for_load_state("networkidle")
                self.page.locator('.el-table__body .el-table__row .el-button').get_by_text('填写').click()
                self.page.wait_for_load_state("networkidle")
                self.page.locator(".el-drawer__body .el-form-item").filter(has_text='进度描述').locator(
                    '.el-textarea__inner').type('占位符', delay=100)
                self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交').click()
                self.page.wait_for_load_state("networkidle")
                self.page.locator('.container .tab-btn').get_by_text('整改措施落实').click()
                self.page.wait_for_load_state("networkidle")

            self.page.locator('.el-table__body .el-table__row .el-button').get_by_text('填写落实情况').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-form-item").filter(has_text='完成日期').get_by_role('combobox').type(date, delay=100)
            self.page.locator(".el-drawer__body .el-form-item").filter(has_text='措施落实情况').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交验证').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【填写落实情况步骤】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def implementation_approval(self):
        """
        落实审批
        """
        try:
            self.page.locator(".el-drawer__body").locator('.tab-btn').get_by_text('措施落实').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-drawer__body .border").filter(has_text='占位符').locator('.el-checkbox').click()
            self.page.locator('.el-drawer__footer').get_by_role("button").get_by_text('审批').click()
            self.page.wait_for_load_state("networkidle")
            self.page.get_by_role('dialog').locator('[placeholder="请输入审批意见"]').type('占位符', delay=100)
            self.page.get_by_role('dialog').get_by_text('确认').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【审批措施落实】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def implementation_verification_prevent(self, usercode):
        """
        落实验证
        """
        try:
            charge = config[usercode]["rolename"]  # 验证人
            self.page.locator(".el-table__row").locator('.el-checkbox__inner').click()
            self.page.get_by_role('region').locator('.el-button').get_by_text('指派验证人员').click()
            self.page.locator(".el-form-item").filter(has_text='指派验证人员').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(charge, exact=True).click()
            self.page.keyboard.press('Escape')
            self.page.locator('.el-dialog__footer').get_by_text('确定').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【落实验证步骤】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def enter_verification_results(self, usercode ,verification_results=True):
        """
        录入验证结果
        verification_results： 验证结果
        """
        try:
            charge = config[usercode]["rolename"]  # 验证人
            self.page.locator(".el-table__row").get_by_role('button').get_by_text('录入验证结果').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-form-item").filter(has_text='验证人员').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(charge, exact=True).click()
            self.page.locator(".el-form-item").filter(has_text='验证日期').get_by_role('combobox').type(date, delay=100)
            self.page.get_by_role('radiogroup').get_by_text('不通过', exact=True).click()

            if verification_results:
                self.page.get_by_role('radiogroup').get_by_text('通过', exact=True).click()
                self.page.locator(".el-form-item").filter(has_text='结束日期').get_by_role('combobox').type(date, delay=100)

            self.page.locator(".el-drawer__body .el-form-item").filter(has_text='验证情况').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交验证结果').click()
        except Exception as e:
            logger.error(f'❌【录入验证结果】失败:{str(e)}')
            raise

    @BasePage.capture_html_on_call
    def verification_and_approval(self):

        """验证审批"""
        try:
            self.page.locator(".el-drawer__body").locator('.tab-btn').get_by_text('落实验证').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-drawer__body .border").filter(has_text='占位符').locator('.el-checkbox').click()
            self.page.locator('.el-drawer__footer').get_by_role("button").get_by_text('审批').click()
            self.page.wait_for_load_state("networkidle")
            self.page.get_by_role('dialog').locator('[placeholder="请输入审批意见"]').type('占位符', delay=100)
            self.page.get_by_role('dialog').get_by_text('确认').click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【审批验证结果】失败:{str(e)}')
            raise
