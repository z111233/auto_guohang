from pages.base_page import BasePage
from utils.logger import logger
from utils.helpers import config, date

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
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='危险源名称').locator(
                '.el-textarea__inner').type(auto_name, delay=100)
            self.page.locator(".el-col").filter(has_text='要素').get_by_text('请选择要素').click()
            self.page.locator('[aria-hidden="false"]').get_by_text('自然条件').click()
            self.page.locator('[role="group"]').filter(has_text='运行状态').locator(".el-select").click()
            self.page.get_by_role('option').get_by_text('老化的').first.click()
            self.page.locator(".el-col").filter(has_text='涉及业务系统').click()
            self.page.locator('[aria-hidden="false"]').get_by_text('组织管理').click()
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='系统工作流程').click()
            self.page.locator('[aria-hidden="false"] .el-cascader-node__label').get_by_text('组织管理').click()
            self.page.locator(".el-form-item").filter(has_text='是否重大危险源').get_by_role('radiogroup').get_by_text(
                '否').click()
            self.page.get_by_role('button').get_by_text('配置桑基图').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator('.el-drawer__body .el-select').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text('空中失控').click()
            self.page.get_by_role('group').get_by_text('空中失控').click()
            self.page.get_by_text('请选择原因').click()
            self.page.get_by_text('等待点识别混淆').click()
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


    def formulate_measures(self, usercode, measure_category='长期措施', matrix_rank='一级'):
        """
        制定措施
        参数：
            auto_name: 自动化名称 str
            measure_category: 措施类别 str
            matrix_rank: 风险等级
        """
        try:

            responsible_unit = config[usercode]['unit']
            responsible_person = config[usercode]['rolename']
            verification_unit = config[usercode]['unit']
            verification_person = config[usercode]['rolename']

            if responsible_unit is None or responsible_person is None or verification_unit is None or verification_person is None:
                raise ValueError("请输入完整数据")
            else:
                responsible_units = responsible_unit.split('-')
                verification_units = verification_unit.split('-')

            # 制定措施并提交
            self.page.locator(".form-card--add").get_by_text('添加').click()
            self.page.wait_for_load_state("networkidle")
            self.page.locator(".el-col").filter(has_text='措施类别').click()
            self.page.locator('[aria-hidden="false"]').get_by_text(measure_category).click()
            self.page.locator(".el-col").filter(has_text='措施类型').click()
            self.page.locator('[aria-hidden="false"]').get_by_text('技术').click()
            self.page.get_by_role('radiogroup').get_by_text('半年', exact=True).click()
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='措施描述').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.locator(".el-col").filter(has_text='责任单位').click()
            for i, unit in enumerate(responsible_units):
                if i == len(responsible_units) - 1:  # len(arr)-1 是最后一个元素的索引
                    self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(
                        unit).click()
                else:
                    self.page.locator('[aria-hidden="false"] .el-select-dropdown__list .el-tree-node__content').filter(
                        has_text=unit).locator('.el-icon').click()
            self.page.locator(".el-col").filter(has_text='责任人员').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(responsible_person).click()
            self.page.locator(".el-card__body .el-row .el-col").filter(has_text='验证标准').locator('.el-textarea__inner').type('占位符', delay=100)
            self.page.locator(".el-col").filter(has_text='验证单位').click()
            for i, unit in enumerate(verification_units):
                if i == len(responsible_units) - 1:  # len(arr)-1 是最后一个元素的索引
                    self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(
                        unit).click()
                else:
                    self.page.locator('[aria-hidden="false"] .el-select-dropdown__list .el-tree-node__content').filter(
                        has_text=unit).locator('.el-icon').click()
            self.page.locator(".el-col").filter(has_text='验证人员').click()
            self.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text(verification_person).click()
            self.page.locator(".el-table__body-wrapper .el-table__row").locator('[style*=background-color]').get_by_text(matrix_rank).first.click()
            self.page.get_by_role('button').get_by_text('保存').click()
            self.page.wait_for_load_state("networkidle")
            logger.info("✅ 【制定措施并提交】步骤成功")
        except Exception as e:
            logger.error(f'❌【制定措施】失败:{str(e)}')
            raise




