import pandas as pd
from openpyxl import load_workbook
import os


def get_filtered_fields(excel_path, page_name, header_row=1):
    """
    根据页面名称，从 Excel 中筛选出对应的字段名列表
    """
    if not os.path.exists(excel_path):
        raise FileNotFoundError(f"Excel 文件不存在: {excel_path}")

    df = pd.read_excel(excel_path, header=header_row)
    df.columns = df.columns.str.strip()

    required_cols = ['页面名称', '字段名']
    for col in required_cols:
        if col not in df.columns:
            raise ValueError(f"列 '{col}' 不存在！当前列：{list(df.columns)}")

    mask = df['页面名称'] == page_name
    filtered = df.loc[mask, '字段名'].dropna().astype(str).str.strip()
    return filtered.tolist()


def update_excel_fields(
    excel_path,
    field_data_list=None,
    buttons=None,
    menu_items=None,
    html_title=None,
    html_fields=None,
    html_steps=None,
    box_button=None,
    moreselect=None,
    html_table=None,
    html_expansion=None,
    html_stepblock=None,
    target_page_name=None
):
    """
    通用 Excel 更新函数，支持多种组件类型
    所有参数均为可选，按需传入
    """
    if not os.path.exists(excel_path):
        raise FileNotFoundError(f"Excel 文件不存在: {excel_path}")

    wb = load_workbook(excel_path)
    ws = wb.active
    updated_rows = 0

    # ========================
    # Step 1: 更新普通字段
    # ========================
    if field_data_list:
        for item in field_data_list:
            label = item.get('label', '').strip() or item.get('default_value', '')
            print(f"\n🔍 正在查找字段 '{label}'（仅限页面 '{target_page_name}'）...")

            found = False
            for row in range(2, ws.max_row + 1):
                page_name = ws[f"A{row}"].value
                field_name = ws[f"B{row}"].value

                if (str(page_name or "").strip() == target_page_name and
                        str(field_name or "").strip() == label):
                    # ✅ 检查 D 列是否非空
                    e_value = ws[f"D{row}"].value
                    if e_value is not None and str(e_value).strip() != "":
                        print(f"✅ 在第 {row} 行找到匹配项（页面: {page_name}，字段: {field_name})")

                        ws[f"G{row}"] = label
                        ws[f"H{row}"] = item.get('type', '')
                        ws[f"I{row}"] = item.get('required', '')
                        ws[f"J{row}"] = item.get('default_value', '')
                        ws[f"K{row}"] = item.get('maxlength', '')

                        print(f"📝 G{row} <- {label}")
                        print(f"📝 H{row} <- {item.get('type')}")
                        print(f"📝 I{row} <- {item.get('required')}")
                        print(f"📝 J{row} <- '{item.get('default_value')}'")
                        print(f"📝 K{row} <- '{item.get('maxlength')}'")

                        found = True
                        updated_rows += 1

            if not found:
                print(f"⚠️ 未在页面 '{target_page_name}' 中找到字段 '{label}'，跳过")

    # ========================
    # Step 2: 更新按钮
    # ========================
    if buttons:
        print(f"\n🔘 开始写入按钮信息...")
        for btn in buttons:
            button_text = btn['text']
            print(f"🔎 查找按钮 [{button_text}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == button_text):
                    ws[f"G{row}"] = btn['text']
                    ws[f"H{row}"] = btn.get('html_type', '')
                    ws[f"I{row}"] = btn.get('disabled', '')
                    print(f"✅ 按钮 [{button_text}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
                    break
            if not found:
                print(f"⚠️ 按钮 [{button_text}] 未找到对应行")

    # ========================
    # Step 3: 更新操作菜单
    # ========================
    if menu_items:
        print(f"\n🔘 开始写入操作菜单信息...")
        for menu in menu_items:
            menu_text = menu['text']
            print(f"🔎 查找菜单项 [{menu_text}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == menu_text):
                    ws[f"G{row}"] = menu['text']
                    ws[f"H{row}"] = menu.get('type', '')
                    ws[f"I{row}"] = menu.get('disabled', '')
                    print(f"✅ 菜单项 [{menu_text}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
                    break
            if not found:
                print(f"⚠️ 菜单项 [{menu_text}] 未找到对应行")

    # ========================
    # Step 4: 更新 HTML 页面标题
    # ========================
    if html_title and html_title.strip():
        print(f"\n🔖 写入页面标题: {html_title}")
        for row in range(2, ws.max_row + 1):
            if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                    str(ws[f"B{row}"].value or "").strip() == "页面标题"):
                ws[f"G{row}"] = html_title
                print(f"✅ 页面标题写入第 {row} 行")
                updated_rows += 1
                break

    # ========================
    # Step 5: 写入 表格标题（字典）
    # ========================
    if html_fields:
        print(f"\n🔘 写入 HTML 表格字段...")
        for field_name, field_value in html_fields.items():
            print(f"🔎 查找表格字段 [{field_name}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == field_name):
                    e_val = ws[f"E{row}"].value
                    if e_val is None or str(e_val).strip() == "":
                        ws[f"G{row}"] = field_name
                        print(f"✅ 表格字段 [{field_name}] 写入第 {row} 行")
                        found = True
                        updated_rows += 1
                        break
            if not found:
                print(f"⚠️ 表格字段 [{field_name}] 未找到")

    # ========================
    # Step 6: 写入 表格字段内容
    # ========================
    if html_table:
        print(f"\n🔘 开始写入表格信息到 G、H、I 列（按字段名匹配按钮文本）...")
        for table in html_table:
            tables = table['label']
            print(f"🔎 尝试查找字段名 = 按钮文本 [{tables}] 的行...")

            found = False
            for row in range(2, ws.max_row + 1):
                page_name = ws[f"A{row}"].value
                field_name = ws[f"B{row}"].value

                # 匹配：页面名一致 + 字段名 == 按钮文本
                if (str(page_name or "").strip() == target_page_name and
                        str(field_name or "").strip() == tables):
                    # ✅ 检查 E 列是否非空
                    e_value = ws[f"E{row}"].value
                    if e_value is None or str(e_value).strip() == "":
                        print(f"✅ 在第 {row} 行找到匹配项（页面: {page_name}，菜单: {field_name}）")
                        # 写入 G, H, I 列（按钮信息）
                        ws[f"G{row}"] = table['label']  # 按钮类型，如 "primary"
                        print(f"📝 G{row} <- {table['label']}")
                        found = True
                        updated_rows += 1
                        break  # 一个按钮只写一行，找到即停
            if not found:
                print(f"⚠️ 未在页面 '{target_page_name}' 中找到字段 '{tables}'，跳过")

    # ========================
    # Step 7: 写入 HTML 状态步骤（去重）
    # ========================
    if html_steps:
        print(f"\n🔘 写入状态步骤...")
        unique_steps = {step['step_name']: step for step in html_steps}
        for step_name in unique_steps:
            print(f"🔎 查找步骤 [{step_name}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == step_name):
                    ws[f"G{row}"] = step_name
                    print(f"✅ 步骤 [{step_name}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
                    break
            if not found:
                print(f"⚠️ 步骤 [{step_name}] 未找到")

    # ========================
    # Step 8: 写入单选框/选项（box_button）
    # ========================
    if box_button:
        print(f"\n🔘 写入选项信息...")
        for opt in box_button:
            opt_label = opt.get('label', '')
            print(f"🔎 查找选项 [{opt_label}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == opt_label):
                    ws[f"G{row}"] = opt_label
                    ws[f"H{row}"] = opt.get('attributes', '')
                    print(f"✅ 选项 [{opt_label}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
                    break
            if not found:
                print(f"⚠️ 选项 [{opt_label}] 未找到")

    # ========================
    # Step 9: 写入多级下拉（moreselect）
    # ========================
    if moreselect:
        print(f"\n🔘 写入多级下拉选项...")
        for default_val in moreselect:
            label_name = f"影响范围-{default_val}"
            print(f"🔎 查找字段 [{label_name}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == label_name):
                    ws[f"G{row}"] = label_name
                    ws[f"H{row}"] = "select"
                    ws[f"I{row}"] = "FALSE"
                    ws[f"J{row}"] = default_val
                    print(f"✅ 多级下拉 [{label_name}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
            if not found:
                print(f"⚠️ 多级下拉字段 [{label_name}] 未找到")

    # ========================
    # Step 10: 写入展开项（expansion_items）
    # ========================
    if html_expansion:
        print(f"\n🔘 写入展开项...")
        for expansion in html_expansion:
            expansion_label = expansion.get('label', '')
            print(f"🔎 查找选项 [{expansion_label}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == expansion_label):
                    ws[f"G{row}"] = expansion_label
                    ws[f"H{row}"] = expansion.get('type', '')
                    ws[f"I{row}"] = expansion.get('required', '')
                    ws[f"J{row}"] = expansion.get('default_value', '')
                    print(f"✅ 选项 [{expansion_label}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
                    break
            if not found:
                print(f"⚠️ 选项 [{expansion_label}] 未找到")

    # ========================
    # Step 11: 写入步骤项（stepblock_items）
    # ========================
    if html_stepblock:
        print(f"\n🔘 写入步骤项...")
        for stepblock in html_stepblock:
            stepblock_label = stepblock.get('label', '')
            print(f"🔎 查找选项 [{stepblock_label}]...")
            found = False
            for row in range(2, ws.max_row + 1):
                if (str(ws[f"A{row}"].value or "").strip() == target_page_name and
                        str(ws[f"B{row}"].value or "").strip() == stepblock_label):
                    ws[f"G{row}"] = stepblock_label
                    ws[f"H{row}"] = stepblock.get('type', '')
                    ws[f"I{row}"] = stepblock.get('required', '')
                    print(f"✅ 选项 [{stepblock_label}] 写入第 {row} 行")
                    found = True
                    updated_rows += 1
                    break
            if not found:
                print(f"⚠️ 选项 [{stepblock_label}] 未找到")


    # 保存
    wb.save(excel_path)
    print(f"\n🎉 共更新 {updated_rows} 行，Excel 文件已保存！")
    return updated_rows


def process_page_fields(
    excel_path,
    page_name,
    field_data_list=None,
    buttons=None,
    menu_items=None,
    html_title=None,
    html_fields=None,
    html_steps=None,
    box_button=None,
    moreselect=None,
    html_table=None,
    html_expansion=None,
    html_stepblock=None,
    header_row=1
):
    """
    主流程：统一入口，按需传参
    """
    print(f"📌 正在处理页面: {page_name}")
    valid_fields = get_filtered_fields(excel_path, page_name, header_row)
    print(f"✅ 属于页面 [{page_name}] 的字段: {valid_fields}")

    updated_count = update_excel_fields(
        excel_path=excel_path,
        field_data_list=field_data_list,
        buttons=buttons,
        menu_items=menu_items,
        html_title=html_title,
        html_fields=html_fields,
        html_steps=html_steps,
        box_button=box_button,
        moreselect=moreselect,
        html_table=html_table,
        html_expansion=html_expansion,
        html_stepblock=html_stepblock,
        target_page_name=page_name
    )
    return updated_count