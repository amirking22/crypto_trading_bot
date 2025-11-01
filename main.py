import asyncio
import time
import sys
import os

# اضافه کردن مسیر پروژه به sys.path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from config.settings import settings
from data.fetcher import data_fetcher
from analysis.signal_generator import signal_generator
from telegram.bot import telegram_bot
from telegram.messaging import MessageManager
from utils.logger import logger
from utils.helpers import helpers

class CryptoTraderBot:
    def __init__(self):
        self.is_running = False
        self.message_manager = MessageManager(telegram_bot)
        self.last_analysis_time = None
        
    async def initialize(self):
        """مقداردهی اولیه ربات"""
        logger.info("🤖 Starting Crypto Trading Bot...")
        
        # بررسی تنظیمات ضروری
        if settings.TELEGRAM_BOT_TOKEN == "YOUR_BOT_TOKEN_HERE":
            logger.error("❌ Please set Telegram bot token in config/settings.py")
            return False
        
        if not settings.TELEGRAM_ADMIN_IDS or settings.TELEGRAM_ADMIN_IDS[0] == "YOUR_TELEGRAM_ID_HERE":
            logger.error("❌ Please set your Telegram ID in config/settings.py")
            return False
        
        await self.message_manager.send_status_update("startup")
        logger.info("✅ Bot initialized successfully")
        return True
    
    async def run_analysis_cycle(self):
        """اجرای سیکل تحلیل"""
        try:
            logger.info("🔍 Starting market analysis...")
            await self.message_manager.send_status_update("analyzing")
            
            # دریافت داده‌ها
            market_data = await data_fetcher.fetch_multiple_symbols(
                settings.SYMBOLS, 
                settings.TIMEFRAMES
            )
            
            # تحلیل داده‌ها و تولید سیگنال
            all_signals = []
            for symbol, timeframes_data in market_data.items():
                signals = signal_generator.analyze_symbol(timeframes_data)
                for signal in signals:
                    signal['symbol'] = symbol  # اضافه کردن نام نماد
                    all_signals.append(signal)
            
            # فیلتر سیگنال‌های با کیفیت
            quality_signals = [s for s in all_signals if s['score'] >= settings.MIN_SCORE]
            
            # ارسال نتایج
            if quality_signals:
                logger.info(f"🎯 Found {len(quality_signals)} quality signals")
                await self.message_manager.send_signal_alerts(quality_signals)
            else:
                logger.info("ℹ️ No quality signals found")
            
            await self.message_manager.send_status_update("analysis_complete", {
                'signal_count': len(quality_signals)
            })
            
            self.last_analysis_time = time.time()
            return True
            
        except Exception as e:
            logger.error(f"❌ Analysis error: {e}")
            await self.message_manager.send_status_update("error", {
                'error': str(e)
            })
            return False
    
    async def main_loop(self):
        """لوپ اصلی ربات"""
        if not await self.initialize():
            return
        
        self.is_running = True
        logger.info("🔄 Starting main loop...")
        
        while self.is_running:
            try:
                await self.run_analysis_cycle()
                
                # انتظار برای سیکل بعدی
                logger.info(f"⏳ Waiting {settings.ANALYSIS_INTERVAL} seconds...")
                await asyncio.sleep(settings.ANALYSIS_INTERVAL)
                
            except KeyboardInterrupt:
                logger.info("🛑 Bot stopped by user")
                break
            except Exception as e:
                logger.error(f"❌ Main loop error: {e}")
                await asyncio.sleep(60)  # انتظار در صورت خطا
    
    def stop(self):
        """توقف ربات"""
        self.is_running = False
        logger.info("🛑 Stopping bot...")

# اجرای ربات
async def main():
    bot = CryptoTraderBot()
    await bot.main_loop()

if __name__ == "__main__":
    # اجرای اصلی
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("👋 Bot stopped")
    except Exception as e:
        print(f"💥 Fatal error: {e}")
