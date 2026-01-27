from utils.logger import logger
import os
import inspect
from functools import wraps
from openpyxl import Workbook, load_workbook

# ========== Excel配置（可自定义） ==========
EXCEL_FILE_PATH = "config\page_html_mapping.xlsx"  # Excel保存路径
EXCEL_SHEET_NAME = "html_mapping"  # 工作表名称


class BasePage:
    def __init__(self, page):
        self.page = page
        self._html_captured = False  # 控重标记：确保一个page实例仅抓取一次HTML
        # 初始化Excel（创建文件+表头，仅首次执行）
        self._init_excel()

    # ========== 原有基础方法（完全保留，无修改） ==========
    def open(self, url: str):
        self.page.goto(url, timeout=60000, wait_until="networkidle")

    def fill(self, selector: str, text: str):
        self.page.locator(selector).fill(text)

    def click(self, selector: str):
        self.page.locator(selector).click()

    def click_by_text(self, role: str, name: str = None):
        if name:
            self.page.get_by_text(role, name=name).click()
        else:
            self.page.get_by_text(role).click()

    def click_by_role(self, role: str, name: str = None):
        if name:
            self.page.get_by_role(role, name=name).click()
        else:
            self.page.get_by_role(role).click()

    def wait_for_url(self, url: str, timeout: int = 30000) -> None:
        logger.info(f"⏳ 等待页面跳转")
        self.page.wait_for_url(f"**{url}**", timeout=timeout)

    # ========== 核心：Excel初始化（创建表头） ==========
    def _init_excel(self):
        """初始化Excel文件，仅首次运行时创建表头"""
        if not os.path.exists(EXCEL_FILE_PATH):
            wb = Workbook()
            ws = wb.active
            ws.title = EXCEL_SHEET_NAME
            # 表头调整：新增「HTML源码」列，移除「HTML文件路径」列
            headers = ["页面类名", "执行方法名", "py文件路径", "HTML源码"]
            ws.append(headers)
            # 调整列宽（避免HTML内容显示不全）
            ws.column_dimensions['A'].width = 25  # 页面类名
            ws.column_dimensions['B'].width = 20  # 执行方法名
            ws.column_dimensions['C'].width = 50  # py文件路径
            ws.column_dimensions['D'].width = 100  # HTML源码
            wb.save(EXCEL_FILE_PATH)
            logger.info(f"✅ Excel文件初始化完成：{os.path.abspath(EXCEL_FILE_PATH)}")

    # ========== 核心：写入Excel（含HTML源码） ==========
    def _write_html_to_excel(self, method_name: str):
        """
        抓取HTML源码并写入Excel（仅一次）
        :param method_name: 当前执行的方法名
        """
        if self._html_captured:
            return  # 已抓取过，直接返回

        try:
            # 1. 等待页面完全加载，确保HTML完整
            self.page.wait_for_load_state("networkidle")

            # 2. 获取核心关联信息
            page_class_name = self.__class__.__name__  # 页面类名（如AddHazardSource）
            py_file_path = os.path.abspath(inspect.getfile(self.__class__))  # py文件绝对路径
            page_html = self.page.content()  # 抓取完整HTML源码

            # 3. 加载Excel并写入数据
            wb = load_workbook(EXCEL_FILE_PATH)
            ws = wb[EXCEL_SHEET_NAME]

            # 组装数据行：页面类名 | 方法名 | py路径 | HTML源码
            row_data = [
                page_class_name,
                method_name,
                py_file_path,
                page_html  # 直接存入HTML源码，不再生成独立文件
            ]
            ws.append(row_data)

            # 保存并关闭Excel
            wb.save(EXCEL_FILE_PATH)
            wb.close()

            # 标记为已抓取，避免重复写入
            self._html_captured = True
            logger.info(f"✅ HTML源码已写入Excel：页面类={page_class_name}，方法={method_name}")
        except Exception as e:
            logger.error(f"❌ 写入HTML到Excel失败：{str(e)}")
            raise

    # ========== 装饰器：触发HTML抓取+Excel写入 ==========
    @classmethod
    def capture_html_on_call(cls, func):
        @wraps(func)
        def wrapper(self, *args, **kwargs):
            # 获取当前执行的方法名
            method_name = func.__name__
            # 抓取HTML并写入Excel（仅一次）
            self._write_html_to_excel(method_name)
            # 执行原方法业务逻辑
            return func(self, *args, **kwargs)

        return wrapper
