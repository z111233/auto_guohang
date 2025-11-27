import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.page_assert_tools import PageAssertTools
from pages.page_jump_tools import PageJumpTools
from pages.risk_task.add_hazard_source_page import AddHazardSource
from pages.dialog_page import DialogPage
from pages.risk_task.risk_details_page import RiskDetailsPage
from pages.risk_task.risk_task_page import RiskTask

from utils.excel_reader import get_test_account
from utils.helpers import auto_name
from utils.logger import  logger


@pytest.mark.order(1)
def test_risk_task_process(browser, page):

    try:

        risk_officer = get_test_account('login_auto_fxzy_2')
        risk_manager = get_test_account('login_auto_fxjl_2')
        responsible_person = get_test_account('login_auto_fxzy_2')
        verification_person = get_test_account('login_fxzd_auto_3')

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
        risk_task.add_risk_task(auto_name)

        # 识别危险源
        risk_detail=RiskDetailsPage(page)
        risk_detail.identify_hazards()

        # 新建危险源
        add_hazard_source = AddHazardSource(page)
        add_hazard_source.add_hazard_source(auto_name)

        # 分析评价
        add_hazard_source.analysis_and_evaluation(auto_name, matrix_rank='一级')

        # 制定措施并提交审批
        add_hazard_source.formulate_measures(risk_officer)
        risk_detail.submit_to_manager(auto_name)
        home_page.quit(page)

        # 本级经理审批
        logger.info('▶ 本级经理审批')
        login_page.login(risk_manager)
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        PageJumpTools.jump_to_detail_page(auto_name,button='审批')
        risk_detail.pass_the_measure_approval(auto_name)
        home_page.quit(page)

        # 责任人填写落实情况并提交
        logger.info('▶ 责任人填写落实情况并提交')
        login_page.login(responsible_person)
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        PageJumpTools.jump_to_detail_page(auto_name, button='处理')
        PageJumpTools.jump_to_step_pages('措施落实')
        dialog_page = DialogPage(page)
        dialog_page.input_the_implementation_status()
        home_page.quit(page)

        # 验证人落实验证并提交验证结果ll
        logger.info('▶ 验证人落实验证并提交验证结果')
        login_page.login(verification_person)
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        PageJumpTools.jump_to_implementation_verification_page(auto_name)
        dialog_page.implementation_verification_risk()

        # 措施更新
        home_page.page.reload()
        PageJumpTools.jump_to_step_pages('措施落实')
        dialog_page.update_measures()

        # 进入断言测试
        logger.info('进入断言测试')
        home_page.page.reload()
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        PageAssertTools.assert_test_risk_task(auto_name)
        logger.info('✅ ======================【风险任务基本流程】执行成功======================')

    except Exception as ex:
        logger.error(f'测试异常，中止原因：{ex}')
        raise

