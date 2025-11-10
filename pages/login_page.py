import constants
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
        logger.info("✅ 登录成功！")

    def login_manager(self) -> None:
        """
        本级经理登录
        :return:
        """
        # 校验 MANAGER_CODE 有效性（排除空字符串、纯空格等情况）
        if not (constants.MANAGER_CODE and str(constants.MANAGER_CODE).strip()):
            logger.warning("⚠️ 经理登录失败：MANAGER_CODE 为空或无效（忽略登录）")
            return

        # 经理登录
        try:
            if constants.MANAGER_CODE is not None:
                logger.info('👤 登录本级经理')
                self.login(constants.MANAGER_CODE)
        except Exception as e:
            error = f"❌ 经理登录失败，工号：{constants.MANAGER_CODE}，错误原因：{str(e)}"
            logger.error(error, exc_info=True)
            raise  ValueError(error)

    def login_charge_person(self):
        """
        负责人登录
        :return:
        """
        # 校验 RESPONSIBLE_CODE 有效性（排除空字符串、纯空格等情况）
        if not (constants.RESPONSIBLE_CODE and str(constants.RESPONSIBLE_CODE).strip()):
            logger.warning("⚠️ 责任人登录失败：CHARGE_CODE 为空或无效（忽略登录）")
            return

        # 负责人登录
        try:
            if constants.RESPONSIBLE_CODE is not None:
                logger.info('👤 登录责任人员')
                self.login(constants.RESPONSIBLE_CODE)
        except Exception as e:
            error = f"❌ 责任人登录失败，工号：{constants.RESPONSIBLE_CODE}，错误原因：{str(e)}"
            logger.error(error, exc_info=True)
            raise ValueError(error)

    def login_verifier_person(self):
        """
        验证人登录
        :return:
        """
        # 校验 VERIFIER_CODE 有效性（排除空字符串、纯空格等情况）
        if not (constants.VERIFIER_CODE and str(constants.VERIFIER_CODE).strip()):
            logger.warning("⚠️ 验证人登录失败：VERIFIER_CODE 为空或无效（忽略登录）")
            return

        # 验证人登录
        try:
            if constants.VERIFIER_CODE is not None:
                logger.info('👤 登录验证人员')
                self.login(constants.VERIFIER_CODE)
        except Exception as e:
            error = f"❌ 验证人登录失败，工号：{constants.VERIFIER_CODE}，错误原因：{str(e)}"
            logger.error(error, exc_info=True)
            raise ValueError(error)

