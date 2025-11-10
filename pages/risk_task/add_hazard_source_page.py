from pages.base_page import BasePage
from utils.logger import logger
from utils.helpers import config, date
import constants

class AddHazardSource(BasePage):
    """
    风险任务-风险管理任务-新增危险源页
    """
    def add_hazard_source(self, auto_name):
        """
        新增危险源
        """
        try:
            self.page.get_by_role('button').get_by_text('新增危险源').click()
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='危险源名称').locator('.el-textarea__inner').type(auto_name, delay=100)
            self.page.locator(".el-col").filter(has_text='要素').get_by_text('请选择要素').click()
            self.page.locator('[aria-hidden="false"]').get_by_text('自然条件').click()
            self.page.locator(".el-col").filter(has_text='涉及业务系统').click()
            self.page.locator('[aria-hidden="false"]').get_by_text('组织管理').click()
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='系统工作流程').click()
            self.page.locator('[aria-hidden="false"] .el-cascader-node__label').get_by_text('组织管理').click()
            self.page.locator(".el-form-item").filter(has_text='是否重大危险源').get_by_role('radiogroup').get_by_text('否').click()
            self.page.get_by_role('button').get_by_text('配置桑基图').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator('.el-drawer__body .el-select').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text('空中失控').click()
            self.page.get_by_role('group').get_by_text('空中失控').click()
            self.page.get_by_text('请选择原因').click()
            self.page.get_by_text('积水冰雪打滑').click()
            self.page.locator('.el-drawer__footer').get_by_role('button').get_by_text('保存').click()
            self.page.locator('.items-center').get_by_role('button').get_by_text('保存').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【新增危险源】步骤成功")
        except Exception as e:
            logger.error(f'❌【新增危险源】失败:{str(e)}')


    def analysis_and_evaluation(self, auto_name, action='采取', matrix_rank='一级'):
        """
        分析评价
        参数：
            auto_name: 自动化名称
            action: 采取措施按钮
            matrix_rank: 矩阵等级
        """
        try:
            self.page.locator(".form-card--add").get_by_text('添加').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='手册依据').locator('.el-input__inner').type(auto_name,delay=100)
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='章节/条款').locator('.el-input__inner').type('占位符',delay=100)
            self.page.locator(".el-table__body-wrapper .el-table__row").locator('[style*=background-color]').get_by_text(matrix_rank).first.click()

            status=self.page.get_by_role('radiogroup').locator('> .el-radio').first.get_attribute('class')
            if 'is-checked' not in status:
                self.page.get_by_role('radiogroup').get_by_text(action, exact=True).click()
            self.page.get_by_role('button').get_by_text('保存').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【分析评价】步骤成功")
        except Exception as e:
            logger.error(f'❌【分析评价】失败:{str(e)}')


    def formulate_measures(self, usercode, measure_category='长期', matrix_rank='一级'):
        """
        制定措施
        参数：
            auto_name: 自动化名称 str
            measure_category: 措施类别 str
            matrix_rank: 风险等级
        """
        try:
            # 制定措施并提交
            self.page.locator(".form-card--add").get_by_text('添加').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-col").filter(has_text='措施类别').click()
            self.page.locator('[aria-hidden="false"]').get_by_text(measure_category).click()
            self.page.locator(".el-col").filter(has_text='措施类型').click()
            self.page.locator('[aria-hidden="false"]').get_by_text('技术').click()
            self.page.get_by_role('radiogroup').get_by_text('半年', exact=True).click()
            self.page.locator(".el-col").filter(has_text='责任单位').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(constants.RESPONSIBLE_UNIT).click()
            self.page.locator(".el-col").filter(has_text='责任人员').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(constants.RESPONSIBLE_PERSON).click()
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='验证标准').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.locator(".el-col").filter(has_text='验证单位').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(constants.VERIFICATION_UNIT).click()
            self.page.locator(".el-col").filter(has_text='验证人员').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(constants.VERIFICATION_PERSON).click()
            self.page.locator(".el-table__body-wrapper .el-table__row").locator('[style*=background-color]').get_by_text(matrix_rank).first.click()
            self.page.get_by_role('button').get_by_text('保存').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【制定措施并提交】步骤成功")
        except Exception as e:
            logger.error(f'❌【制定措施】失败:{str(e)}')
            raise


    def submit_to_manager(self, auto_name):
        """
        提交风险经理
        """
        try:
            self.page.locator(".el-table__row").filter(has_text=auto_name).get_by_role('button').get_by_text('处理').click()
            self.page.wait_for_load_state("networkidle")
            self.page.get_by_role('button').get_by_text('提交审批').click()
            self.page.get_by_role('radiogroup').get_by_text('本级风险经理', exact=True).click()
            self.page.get_by_role('button').get_by_text('提交', exact=True).click()
            self.page.wait_for_load_state("networkidle")
        except Exception as e:
            logger.error(f'❌【措施提交风险经理】失败:{str(e)}')
            raise


    def input_the_implementation_status(self):
        """
        填写落实情况
        """
        try:
            self.page.locator('.el-table__body .el-table__row .el-button').get_by_text('填写落实情况').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-drawer__body .el-form-item").filter(has_text='措施落实情况').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交验证').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【填写落实情况】步骤成功")
        except Exception as e:
            logger.error(f'❌【填写落实情况】失败:{str(e)}')
            raise


    def implementation_verification(self):
        """
        落实验证步骤操作
        """
        try:
            self.page.locator('.el-table__body .el-table__row .el-button').get_by_text('录入验证结果').click()
            self.page.wait_for_load_state("networkidle") # 等待网络
            self.page.locator(".el-form-item").filter(has_text='措施落实情况').get_by_role('radiogroup').get_by_text('验证通过').click()
            self.page.locator(".el-form-item").filter(has_text='验证日期').get_by_role('combobox').type(date, delay=100)
            self.page.locator(".el-drawer__body .el-form-item").filter(has_text='效果评价').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.get_by_role('dialog').locator('.el-drawer__footer').get_by_text('提交验证结果').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【落实验证】提交验证结果成功")
        except Exception as e:
            logger.error(f'❌【录入验证结果】失败:{str(e)}')
            raise

    def update_measures(self):
        """
        更新措施
        """
        try:
            # 加载等待数据更新完成
            self.page.reload()
            self.page.wait_for_load_state("networkidle")
            self.page.locator('.stepblock').get_by_text('措施更新').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator('.el-button').get_by_text('差异对比').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator('.el-drawer__body .el-select__selection').get_by_text('请选择措施级别').click()
            self.page.get_by_role("option").get_by_text('部门级').click()
            self.page.locator('[placeholder="请输入手册依据"]').type('测试占位符', delay=100)
            self.page.locator('[placeholder="请输入章节条款"]').type('测试占位符', delay=100)
            self.page.locator('[placeholder="请输入措施描述"]').type('测试占位符', delay=100)
            self.page.locator('.dialog-footer').get_by_text('提交', exact=True).first.click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【措施更新】成功")
        except Exception as e:
            logger.error(f'❌【措施更新】失败:{str(e)}')
            raise

