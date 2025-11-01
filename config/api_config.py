import ccxt
import requests

class APIConfig:
    # تنظیمات API صرافی‌ها
    EXCHANGES = {
        'binance': {
            'class': ccxt.binance,
            'public': True,
            'rateLimit': 1000,
            'enableRateLimit': True
        },
        'bybit': {
            'class': ccxt.bybit,
            'public': True,
            'rateLimit': 1000,
            'enableRateLimit': True
        },
        'kucoin': {
            'class': ccxt.kucoin,
            'public': True,
            'rateLimit': 1000,
            'enableRateLimit': True
        },
        'okx': {
            'class': ccxt.okx,
            'public': True,
            'rateLimit': 1000,
            'enableRateLimit': True
        }
    }
    
    # TradingView API برای داده‌های تکمیلی
    TRADINGVIEW_CONFIG = {
        'scanner_url': 'https://scanner.tradingview.com/crypto/scan',
        'screener': 'crypto'
    }
    
    @staticmethod
    def get_exchange_instance(name):
        config = APIConfig.EXCHANGES.get(name)
        if config:
            return config['class'](config)
        return None

api_config = APIConfig()
