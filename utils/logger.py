import logging
import os

"""
    日志封装
"""
import logging
import os
from datetime import datetime
from logging.handlers import RotatingFileHandler

def get_logger(
    name="test_logger",
    level=logging.INFO,
    log_dir="logs",
    max_bytes=10 * 1024 * 1024,  # 10MB
    backup_count=5
):
    """增强版日志封装"""
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    os.makedirs(log_dir, exist_ok=True)
    log_file = os.path.join(log_dir, f"test_{timestamp}.log")

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)  # 总体设为 DEBUG

    if not logger.handlers:
        # 文件处理器：DEBUG 及以上
        fh = RotatingFileHandler(log_file, maxBytes=max_bytes, backupCount=backup_count, encoding="utf-8")
        fh.setLevel(logging.DEBUG)

        # 控制台处理器：INFO 及以上
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)

        formatter = logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s")
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)

        logger.addHandler(fh)
        logger.addHandler(ch)

    return logger

logger = get_logger()