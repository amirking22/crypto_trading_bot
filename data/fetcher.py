import ccxt
import pandas as pd
import asyncio
import aiohttp
from datetime import datetime, timedelta
from ..config.api_config import api_config

class DataFetcher:
    def __init__(self):
        self.exchanges = {}
        self.setup_exchanges()
    
    def setup_exchanges(self):
        """تنظیم اتصال به صرافی‌ها"""
        for name, config in api_config.EXCHANGES.items():
            try:
                self.exchanges[name] = config['class'](config)
                print(f"✅ Connected to {name}")
            except Exception as e:
                print(f"❌ Failed to connect to {name}: {e}")
    
    async def fetch_ohlcv(self, symbol, timeframe, limit=100):
        """دریافت داده‌های کندل استیک از صرافی‌ها"""
        ohlcv_data = {}
        
        for exchange_name, exchange in self.exchanges.items():
            try:
                # دریافت داده از صرافی
                ohlcv = exchange.fetch_ohlcv(symbol, timeframe, limit=limit)
                df = pd.DataFrame(ohlcv, columns=['timestamp', 'open', 'high', 'low', 'close', 'volume'])
                df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
                df.set_index('timestamp', inplace=True)
                
                ohlcv_data[exchange_name] = df
                print(f"📊 Fetched {symbol} {timeframe} from {exchange_name}")
                
                # رعایت محدودیت Rate Limit
                await asyncio.sleep(exchange.rateLimit / 1000)
                
            except Exception as e:
                print(f"❌ Error fetching {symbol} from {exchange_name}: {e}")
                continue
        
        return ohlcv_data
    
    async def fetch_multiple_symbols(self, symbols, timeframes):
        """دریافت داده برای چندین نماد و تایم‌فریم"""
        all_data = {}
        
        for symbol in symbols:
            all_data[symbol] = {}
            for timeframe in timeframes:
                all_data[symbol][timeframe] = await self.fetch_ohlcv(symbol, timeframe)
        
        return all_data

data_fetcher = DataFetcher()
