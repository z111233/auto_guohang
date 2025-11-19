from pages.base_page import BasePage
from utils.helpers import config
from utils.logger import logger


class LoginPage(BasePage):
    # ✅ 使用 CSS 选择器（根据你实际页面修改）
    USERNAME_SELECTOR = "input[placeholder='请输入用户名']"
    PASSWORD_SELECTOR = "input[placeholder='请输入密码']"
    CODE = "input[placeholder='请输入计算结果']"

    def open_login(self) -> None:
        """打开登录页"""
        full_url = config["base_url"]
        self.open(full_url)

    def login(self, usercode: str = None) -> None:

        username = ''
        password = ''

        # 从 config 获取默认值
        if usercode is not None:
            username = config[usercode]["username"]
            password = config[usercode]["password"]

        if username is not None and username != '' and password is not None and password != '':
            self.login_by_password(username, password)
        else:
            logger.error("❌ 没有找到登录账号，登录失败")
            raise ValueError("用户编号（usercode）不能为空")

    def login_by_password(self, username: str = None, password: str = None) -> None:

        """
        根据账号密码登录
        """
        logger.info("🔐 开始登录流程...")
        self.fill(self.USERNAME_SELECTOR, username)
        self.fill(self.PASSWORD_SELECTOR, password)
        self.fill(self.CODE, 'qw@$dfa')
        self.click_by_role("button", name="登录")

        # ✅ 验证登录成功：等待跳转到主页（根据你的 home_path）
        self.wait_for_url(config["home_path"],timeout=100000)
        # logger.info("✅ 登录成功！")



