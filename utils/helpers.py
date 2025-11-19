import os
import yaml
from datetime import datetime
date = datetime.today().strftime("%Y-%m-%d")



def load_config(config_path="config/config.yaml"):
    """加载 YAML 配置文件，支持从当前文件目录向上查找"""
    # 如果是相对路径，从当前文件所在目录向上找
    if not os.path.isabs(config_path):
        # 从 config.py 所在目录向上找 config.yaml
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)  # 假设 utils 在项目根目录下
        config_path = os.path.join(project_root, config_path)

    config_path = os.path.normpath(config_path)

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"❌ 配置文件 {config_path} 不存在，请检查路径！")

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return config

def update_run_config(config_path="config/auto.yaml"):
    """
    自动化更新标识方法 方便HTML中元素的定位及识别
    """

    # 如果是相对路径，从当前文件所在目录向上找
    if not os.path.isabs(config_path):
        # 从 config.py 所在目录向上找 config.yaml
        current_dir = os.path.dirname(os.path.abspath(__file__))
        project_root = os.path.dirname(current_dir)  # 假设 utils 在项目根目录下
        config_path = os.path.join(project_root, config_path)

    config_path = os.path.normpath(config_path)

    if not os.path.exists(config_path):
        raise FileNotFoundError(f"❌ 配置文件 {config_path} 不存在，请检查路径！")

    with open(config_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)

    # 获取当前计数
    count = config['auto']['run_count']
    count += 1

    # 更新配置
    config['auto'] = {
        'run_count': count,
        'last_run': datetime.now()
    }

    # 写回配置文件（保持原格式）
    with open(config_path, "w", encoding="utf-8") as f:
        yaml.dump(config, f, allow_unicode=True, default_flow_style=False)

    return count


config = load_config()
count = update_run_config()
auto_name = f'自动化测试_{date}_{count}'
# auto_name = f'自动化测试_2025-11-15_54'