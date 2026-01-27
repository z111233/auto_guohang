import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.page_assert_tools import PageAssertTools
from pages.page_jump_tools import PageJumpTools
from pages.risk_task.risk_task_page import RiskTask
from utils.helpers import date


from utils.excel_reader import get_test_account
from utils.helpers import auto_name
from utils.logger import  logger

def test_ai_web(browser, page):


    try:

        risk_officer = get_test_account('login_auto_fxzy_2')

        # 登录
        login_page = LoginPage(page)
        login_page.open_login()
        login_page.login(risk_officer)

        # 工具初始化
        PageJumpTools.init(page)
        PageAssertTools.init(page)

        logger.info(f'======================执行【风险任务基本流程】 自动化测试编号：{auto_name}======================')

        home_page = HomePage(page)
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')

        logger.info('▶ 开始问题分析、分析评价、制定措施步骤')
        # 新建风险任务
        risk_task = RiskTask(page)
        risk_task.page.locator('.el-card__body .items-center').get_by_text("定期评估").first.click()
        risk_task.page.locator(".el-form-item").filter(has_text='任务名称').locator('.el-input__inner').type(auto_name,
                                                                                                        delay=100)
        risk_task.page.locator(".el-form-item").filter(has_text='背景描述').locator('.el-textarea__inner').type("占位符",
                                                                                                           delay=100)
        risk_task.page.locator(".el-form-item").filter(has_text='任务要求').locator('.el-textarea__inner').type("占位符",
                                                                                                           delay=100)
        risk_task.page.locator(".el-form-item").filter(has_text='完成时限').get_by_role('combobox').type(date, delay=100)
        risk_task.page.get_by_role("button").get_by_text('提交').click()
        risk_task.page.wait_for_load_state("networkidle")

        # 识别危险源
        risk_task.page.get_by_role('button').get_by_text('识别危险源').click()
        risk_task.page.wait_for_load_state("networkidle")

        # 新建危险源
        risk_task.page.get_by_role('button').get_by_text('新增危险源').click()
        risk_task.page.locator(".el-card__body .el-row .el-col").filter(has_text='危险源名称').locator(
            '.el-textarea__inner').type(auto_name, delay=100)
        risk_task.page.locator(".el-col").filter(has_text='要素').get_by_text('请选择要素').click()
        risk_task.page.locator('[aria-hidden="false"]').get_by_text('自然条件').click()
        risk_task.page.locator('[role="group"]').filter(has_text='运行状态').locator(".el-select").click()
        risk_task.page.get_by_role('option').get_by_text('老化的').first.click()
        risk_task.page.locator(".el-col").filter(has_text='涉及业务系统').click()
        risk_task.page.locator('[aria-hidden="false"]').get_by_text('组织管理').click()
        risk_task.page.locator(".el-card__body .el-row .el-col").filter(has_text='系统工作流程').click()
        risk_task.page.locator('[aria-hidden="false"] .el-cascader-node__label').get_by_text('组织管理').click()
        risk_task.page.locator(".el-form-item").filter(has_text='是否重大危险源').get_by_role('radiogroup').get_by_text(
            '否').click()
        risk_task.page.get_by_role('button').get_by_text('配置桑基图').click()
        risk_task.page.wait_for_load_state("networkidle")
        risk_task.page.locator('.el-drawer__body .el-select').click()
        risk_task.page.locator('[aria-hidden="false"] .el-select-dropdown__list').get_by_text('空中失控').click()
        risk_task.page.get_by_role('group').get_by_text('空中失控').click()
        risk_task.page.get_by_text('请选择原因').click()
        risk_task.page.get_by_text('等待点识别混淆').click()
        risk_task.page.locator('.el-drawer__footer').get_by_role('button').get_by_text('保存').click()
        risk_task.page.locator('.items-center').get_by_role('button').get_by_text('保存').click()
        risk_task.page.wait_for_load_state("networkidle")
        logger.info("✅ 【新增危险源】步骤成功")


        # 进入断言测试
        logger.info('进入断言测试')
        logger.info('✅ ======================【风险任务基本流程】执行成功======================')

    except Exception as ex:
        logger.error(f'测试异常，中止原因：{ex}')
        raise