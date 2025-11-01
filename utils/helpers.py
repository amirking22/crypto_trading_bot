import asyncio
import aiohttp
import requests
from datetime import datetime, timedelta

class Helpers:
    @staticmethod
    async def make_async_request(url, method='GET', headers=None, json_data=None):
        """درخواست HTTP غیرهمزمان"""
        try:
            async with aiohttp.ClientSession() as session:
                if method.upper() == 'GET':
                    async with session.get(url, headers=headers) as response:
                        return await response.json()
                elif method.upper() == 'POST':
                    async with session.post(url, headers=headers, json=json_data) as response:
                        return await response.json()
        except Exception as e:
            print(f"Request error: {e}")
            return None
    
    @staticmethod
    def calculate_percentage_change(old_value, new_value):
        """محاسبه درصد تغییر"""
        if old_value == 0:
            return 0
        return ((new_value - old_value) / old_value) * 100
    
    @staticmethod
    def format_currency(value):
        """فرمت‌دهی اعداد مالی"""
        if value >= 1000:
            return f"{value:,.0f}"
        elif value >= 1:
            return f"{value:,.2f}"
        else:
            return f"{value:.6f}"
    
    @staticmethod
    def is_market_hours():
        """بررسی ساعت بازار"""
        now = datetime.utcnow()
        hour = now.hour
        
        # بهترین ساعات معاملاتی (همپوشانی اروپا و آمریکا)
        return 13 <= hour <= 22  # 10AM - 7PM EST
    
    @staticmethod
    def should_avoid_trading():
        """بررسی زمان‌های پرنوسان"""
        now = datetime.utcnow()
        
        # جمعه‌ها و دوشنبه‌ها
        if now.weekday() in [4, 0]:  # Friday, Monday
            return True
        
        # ساعت اخبار مهم
        if 13 <= now.hour <= 15:  # ساعت انتشار اخبار مهم
            return True
        
        return False

helpers = Helpers()
