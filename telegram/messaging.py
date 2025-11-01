import asyncio
from datetime import datetime
from ..config.settings import settings

class MessageManager:
    def __init__(self, bot_instance):
        self.bot = bot_instance
    
    async def send_status_update(self, status_type, additional_info=None):
        """ارسال پیام وضعیت"""
        message = self._format_status_message(status_type, additional_info)
        
        for admin_id in settings.TELEGRAM_ADMIN_IDS:
            try:
                await self.bot.send_status(admin_id, message)
                await asyncio.sleep(0.1)  # جلوگیری از rate limit
            except Exception as e:
                print(f"❌ Failed to send status to {admin_id}: {e}")
    
    async def send_signal_alerts(self, signals):
        """ارسال سیگنال‌ها"""
        for signal in signals:
            for admin_id in settings.TELEGRAM_ADMIN_IDS:
                try:
                    await self.bot.send_signal(admin_id, signal)
                    await asyncio.sleep(0.1)
                except Exception as e:
                    print(f"❌ Failed to send signal to {admin_id}: {e}")
    
    def _format_status_message(self, status_type, additional_info):
        """فرمت‌دهی پیام وضعیت"""
        base_message = f"⏰ {datetime.now().strftime('%H:%M:%S')}\n"
        
        if status_type == "startup":
            return base_message + "🚀 **ربات تحلیلگر فعال شد**\n📊 شروع بررسی 20 ارز برتر..."
        
        elif status_type == "analyzing":
            return base_message + "🔍 **در حال بررسی بازار...**\n⏳ لطفاً منتظر بمانید"
        
        elif status_type == "analysis_complete":
            signal_count = additional_info.get('signal_count', 0)
            if signal_count > 0:
                return base_message + f"✅ **بررسی کامل شد**\n🎯 {signal_count} سیگنال قوی شناسایی شد"
            else:
                return base_message + "✅ **بررسی کامل شد**\n⚠️ سیگنال قابل توجهی یافت نشد"
        
        elif status_type == "error":
            error_msg = additional_info.get('error', 'Unknown error')
            return base_message + f"❌ **خطا در سیستم**\n{error_msg}"
        
        elif status_type == "rate_limit":
            return base_message + "⏳ **محدودیت API**\nکمی صبر کنید..."
        
        return base_message + "🔧 **وضعیت سیستم**\nهمه چیز نرمال است"
