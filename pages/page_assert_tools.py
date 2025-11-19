

class PageAssertTools():
    """
    页面断言验证方法

    """
    @classmethod
    def init(cls,page):
        cls.page = page



    @classmethod
    def assert_test_risk_task(cls, auto_name : str):
        """
        风险任务断言
        :return:
        """
        cls.page.locator('.el-input [placeholder="请输入风险任务名称"]').fill(auto_name)
        cls.page.keyboard.press('Enter')
        cls.page.wait_for_load_state("networkidle")
        cls.page.locator(".el-table__row").filter(has_text=auto_name).get_by_text('已处理').wait_for()


    @classmethod
    def assert_test_prevent_and_correct_task(cls, auto_name : str):
        """
        预防纠正断言
        :param auto_name:
        :return:
        """
        cls.page.locator('.el-input [placeholder="请输入任务名称"]').fill(auto_name)
        cls.page.keyboard.press('Enter')
        cls.page.wait_for_load_state("networkidle")
        cls.page.locator(".el-table__row").filter(has_text=auto_name).get_by_text('已关闭').wait_for()
