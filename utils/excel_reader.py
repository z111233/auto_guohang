import os

from openpyxl import load_workbook


def get_test_account(account_id):
    """
    根据用户编号获取账号信息
    :param account_id: 用户编号
    :return: 字典格式的账号信息
    """
    current_script_path  = os.path.abspath(__file__)
    project_root = os.path.dirname(os.path.dirname(current_script_path))
    excel_file_path = os.path.join(project_root, 'config', 'data.xlsx')
    wb = load_workbook(excel_file_path)
    ws = wb["login_data"]

    # 读取表头，建立列索引映射
    headers = [cell.value for cell in ws[1]]
    col_map = {header: idx for idx, header in enumerate(headers, 1)}

    # 遍历数据行，匹配用户编号
    for row in ws.iter_rows(min_row=2, values_only=True):
        if row[col_map["用户编号"] - 1] == account_id:
            return {
                "username": row[col_map["用户名"] - 1],
                "password": row[col_map["密码"] - 1],
                "unit": row[col_map["所属单位"] - 1],
                "rolename": row[col_map["角色名称"] - 1],
            }
    return None