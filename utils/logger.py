import logging
import sys
from datetime import datetime
import os

def setup_logger():
    """تنظیم سیستم لاگ‌گیری"""
    
    # ایجاد دایرکتوری لاگ‌ها
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    # فرمت لاگ
    log_format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    
    # logger اصلی
    logger = logging.getLogger('crypto_bot')
    logger.setLevel(logging.INFO)
    
    # هندلر کنسول
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_formatter = logging.Formatter(log_format)
    console_handler.setFormatter(console_formatter)
    
    # هندلر فایل
    log_file = f"logs/bot_{datetime.now().strftime('%Y%m%d')}.log"
    file_handler = logging.FileHandler(log_file, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)
    file_formatter = logging.Formatter(log_format)
    file_handler.setFormatter(file_formatter)
    
    # اضافه کردن هندلرها
    logger.addHandler(console_handler)
    logger.addHandler(file_handler)
    
    return logger

# ایجاد logger گلوبال
logger = setup_logger()
