import os
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from ..config.settings import settings

class TradingBot:
    def __init__(self):
        self.app = None
        self.setup_bot()
    
    def setup_bot(self):
        """تنظیم بات تلگرام"""
        if settings.TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
            print("❌ Please set your Telegram bot token in config/settings.py")
            return
        
        self.app = Application.builder().token(settings.TELEGRAM_BOT_TOKEN).build()
        self.setup_handlers()
    
    def setup_handlers(self):
        """تنظیم هندلرهای بات"""
        # هندلر استارت
        self.app.add_handler(CommandHandler("start", self.start_command))
        
        # هندلر وضعیت
        self.app.add_handler(CommandHandler("status", self.status_command))
        
        # هندلر پیام‌های معمولی
        self.app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, self.handle_message))
    
    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """دستور /start"""
        user_id = str(update.effective_user.id)
        
        if user_id not in settings.TELEGRAM_ADMIN_IDS:
            await update.message.reply_text(
                "❌ **شما به این بات دسترسی ندارید**\n\n"
                "برای اطلاع از امکانات بات با ادمین بات تماس بگیرید."
            )
            return
        
        await update.message.reply_text(
            "🤖 **ربات تحلیلگر حرفه‌ای کریپتو**\n\n"
            "✅ ربات فعال و در حال بررسی بازار\n"
            "📊 20 ارز برتر تحت نظر\n"
            "⏰ بررسی هر 3 دقیقه\n"
            "🔔 ارسال سیگنال‌های با کیفیت\n\n"
            "دستورات:\n"
            "/status - مشاهده وضعیت فعلی\n"
            "/start - نمایش این پیام"
        )
    
    async def status_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """دستور /status"""
        user_id = str(update.effective_user.id)
        
        if user_id not in settings.TELEGRAM_ADMIN_IDS:
            await update.message.reply_text("❌ دسترسی denied")
            return
        
        # اینجا می‌تونی وضعیت فعلی رو برگردونی
        await update.message.reply_text(
            "🔄 **وضعیت ربات:**\n"
            "✅ فعال و در حال کار\n"
            "📈 در حال بررسی بازار...\n"
            "⏱ آخرین بررسی: همین حالا\n"
            "🎯 سیگنال‌های یافت شده: 0"
        )
    
    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        """مدیریت پیام‌های معمولی"""
        user_id = str(update.effective_user.id)
        
        if user_id not in settings.TELEGRAM_ADMIN_IDS:
            await update.message.reply_text(
                "❌ **شما به این بات دسترسی ندارید**\n\n"
                "برای اطلاع از امکانات بات با ادمین بات تماس بگیرید."
            )
            return
        
        await update.message.reply_text(
            "🤖 من فقط سیگنال‌های معاملاتی رو ارسال می‌کنم.\n"
            "برای دیدن وضعیت از /status استفاده کن."
        )
    
    async def send_signal(self, chat_id, signal_data):
        """ارسال سیگنال به کاربر"""
        message = self.format_signal_message(signal_data)
        await self.app.bot.send_message(chat_id=chat_id, text=message, parse_mode='HTML')
    
    async def send_status(self, chat_id, status_message):
        """ارسال وضعیت"""
        await self.app.bot.send_message(chat_id=chat_id, text=status_message)
    
    def format_signal_message(self, signal_data):
        """فرمت‌دهی پیام سیگنال"""
        return f"""
🎯 <b>سیگنال {signal_data['type']} شناسایی شد!</b>

💰 ارز: {signal_data['symbol']}
📊 امتیاز: {signal_data['score']}/100
🎚 تایم‌فریم: {signal_data['timeframe']}

<b>ورود:</b> ${signal_data['entry']:,.2f}
<b>استاپ:</b> ${signal_data['stop_loss']:,.2f}
<b>تیک پروفیت‌ها:</b>
  TP1: ${signal_data['tp1']:,.2f}
  TP2: ${signal_data['tp2']:,.2f}
  TP3: ${signal_data['tp3']:,.2f}

📈 <b>تحلیل فنی:</b>
  RSI: {signal_data['rsi']:.1f}
  ADX: {signal_data['adx']:.1f}
  ATR: {signal_data['atr']:.4f}

⚠️ مدیریت ریسک: حداکثر 2% از سرمایه
        """
    
    def run(self):
        """اجرای بات"""
        if self.app:
            print("🤖 Telegram bot starting...")
            self.app.run_polling()
        else:
            print("❌ Telegram bot not configured")

telegram_bot = TradingBot()
