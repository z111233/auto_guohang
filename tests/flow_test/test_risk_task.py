from pages.home_page import HomePage
from pages.login_page import LoginPage
from constants import get_flow_constants
from pages.risk_task.add_hazard_source_page import AddHazardSource
from pages.risk_task.risk_details_page import RiskDetailsPage
from pages.risk_task.risk_task_page import RiskTask
from utils.config import RISK_TASK_USERCODE
from utils.helpers import auto_name
from utils.logger import  logger


def test_risk_task_process(browser, page):

    # 登录
    login_page = LoginPage(page)
    login_page.open_login()
    login_page.login(RISK_TASK_USERCODE)

    # 创建主界面对象并加载账号配置
    home_page = HomePage(page)
    get_flow_constants(RISK_TASK_USERCODE)

    try:

        logger.info(f'======================执行【风险任务基本流程】 自动化测试编号：{auto_name}======================')
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')

        logger.info('▶ 开始问题分析、分析评价、制定措施步骤')
        # 新建风险任务
        risk_task = RiskTask(page)
        risk_task.add_risk_task(auto_name)
        risk_task.page.locator(".el-table__row").filter(has_text=auto_name).get_by_role('button').get_by_text('处理').click()
        risk_task.page.wait_for_load_state("networkidle")  # 等待网络空闲

        # 识别危险源
        risk_detail=RiskDetailsPage(page)
        risk_detail.identify_hazards()

        # 新建危险源
        add_hazard_source = AddHazardSource(page)
        add_hazard_source.add_hazard_source(auto_name)

        # 分析评价
        add_hazard_source.analysis_and_evaluation(auto_name, matrix_rank='一级')

        # 制定措施并提交审批
        add_hazard_source.formulate_measures(RISK_TASK_USERCODE)
        risk_detail.submit_to_manager(auto_name)
        home_page.quit(page)

        # 本级经理审批
        logger.info('▶ 本级经理审批')
        login_page.login_manager()
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        risk_task.page.locator(".el-table__row").filter(has_text=auto_name).get_by_role('button').get_by_text('审批').click()
        risk_task.page.wait_for_load_state("networkidle")  # 等待网络空闲
        risk_detail.pass_the_measure_approval(auto_name)
        home_page.quit(page)

        # 责任人填写落实情况并提交
        logger.info('▶ 责任人填写落实情况并提交')
        login_page.login_charge_person()
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        risk_task.page.locator(".el-table__row").filter(has_text=auto_name).get_by_role('button').get_by_text('处理').click()
        risk_task.page.wait_for_load_state("networkidle")  # 等待网络空闲
        risk_detail.page.locator('.stepblock').get_by_text('措施落实').click()
        risk_detail.page.wait_for_load_state("networkidle")
        add_hazard_source.input_the_implementation_status()
        home_page.quit(page)

        # 验证人落实验证并提交验证结果
        logger.info('▶ 验证人落实验证并提交验证结果')
        login_page.login_verifier_person()
        home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
        home_page.page.locator('.el-card__body .tab-btn').get_by_text('落实与验证').click()
        risk_detail.page.locator('[class*="flex"][class*="flex-col"]').filter(has_text=auto_name).locator('.stepblock').get_by_text('落实验证').click()
        risk_detail.page.wait_for_load_state("networkidle") # 等待网络
        add_hazard_source.implementation_verification()

        # 措施更新
        add_hazard_source.update_measures()

    except Exception as ex:
        logger.error(f'测试异常，中止原因：{ex}')
        raise

    # 进入断言测试
    logger.info('进入断言测试')
    home_page.page.reload()
    home_page.get_in_by_menu(first_level_menu='风险管理', second_level_menu='风险管理任务')
    home_page.page.locator('.el-input [placeholder="请输入风险任务名称"]').fill(auto_name)
    home_page.page.keyboard.press('Enter')
    home_page.page.wait_for_load_state("networkidle")
    is_exist = home_page.page.locator(".el-table__row").filter(has_text=auto_name).get_by_text('已处理').count()
    assert is_exist == 1
    logger.info('✅ ======================【风险任务基本流程】执行成功======================')


























