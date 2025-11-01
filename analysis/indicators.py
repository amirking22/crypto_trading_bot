import pandas as pd
import numpy as np
import talib

class TechnicalIndicators:
    @staticmethod
    def calculate_rsi(df, period=14):
        """محاسبه RSI"""
        return talib.RSI(df['close'], timeperiod=period)
    
    @staticmethod
    def calculate_atr(df, period=14):
        """محاسبه ATR"""
        return talib.ATR(df['high'], df['low'], df['close'], timeperiod=period)
    
    @staticmethod
    def calculate_adx(df, period=14):
        """محاسبه ADX"""
        return talib.ADX(df['high'], df['low'], df['close'], timeperiod=period)
    
    @staticmethod
    def calculate_ema(df, periods=[8, 21, 100]):
        """محاسبه EMA برای دوره‌های مختلف"""
        emas = {}
        for period in periods:
            emas[f'ema_{period}'] = talib.EMA(df['close'], timeperiod=period)
        return emas
    
    @staticmethod
    def calculate_volume_profile(df, period=20):
        """آنالیز حجم بازار"""
        df['volume_ma'] = df['volume'].rolling(window=period).mean()
        df['volume_ratio'] = df['volume'] / df['volume_ma']
        return df
    
    @staticmethod
    def price_action_analysis(df):
        """آنالیز پرایس اکشن"""
        # تشخیص حمایت و مقاومت
        df['resistance'] = df['high'].rolling(window=10).max()
        df['support'] = df['low'].rolling(window=10).min()
        
        # تشخیص شکست‌ها
        df['breakout'] = df['close'] > df['resistance'].shift(1)
        df['breakdown'] = df['close'] < df['support'].shift(1)
        
        return df
    
    @staticmethod
    def calculate_all_indicators(df):
        """محاسبه تمام اندیکاتورها"""
        # اندیکاتورهای اصلی
        df['rsi'] = TechnicalIndicators.calculate_rsi(df)
        df['atr'] = TechnicalIndicators.calculate_atr(df)
        df['adx'] = TechnicalIndicators.calculate_adx(df)
        
        # EMA ها
        emas = TechnicalIndicators.calculate_ema(df)
        for key, value in emas.items():
            df[key] = value
        
        # حجم و پرایس اکشن
        df = TechnicalIndicators.calculate_volume_profile(df)
        df = TechnicalIndicators.price_action_analysis(df)
        
        return df

indicators = TechnicalIndicators()
