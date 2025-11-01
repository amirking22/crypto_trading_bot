import os
from datetime import datetime

# تنظیمات اصلی
class Settings:
    # آیدی تلگرام شما (فقط شما دسترسی دارید)
    TELEGRAM_ADMIN_IDS = ["YOUR_TELEGRAM_ID_HERE"]  # جایگزین کن با آیدی عددی خودت
    
    # توکن بات تلگرام (خالی بگذار)
    TELEGRAM_BOT_TOKEN = "YOUR_BOT_TOKEN_HERE"
    
    # تنظیمات زمان‌بندی
    ANALYSIS_INTERVAL = 180  # هر 3 دقیقه
    STATUS_UPDATE_INTERVAL = 180  # هر 3 دقیقه
    
    # نمادهای مورد بررسی (20 ارز برتر)
    SYMBOLS = [
        "BTC/USDT", "ETH/USDT", "BNB/USDT", "SOL/USDT", "XRP/USDT",
        "ADA/USDT", "AVAX/USDT", "DOGE/USDT", "DOT/USDT", "LINK/USDT",
        "MATIC/USDT", "LTC/USDT", "UNI/USDT", "ATOM/USDT", "ETC/USDT",
        "XLM/USDT", "ALGO/USDT", "FIL/USDT", "EOS/USDT", "AAVE/USDT"
    ]
    
    # تایم‌فریم‌ها
    TIMEFRAMES = ["15m", "1h", "4h", "1d"]
    
    # حداقل امتیاز برای سیگنال
    MIN_SCORE = 75
    
    # تنظیمات ریسک
    RISK_PER_TRADE = 0.02  # 2% از سرمایه در هر معامله

settings = Settings()
