import pandas as pd
from datetime import datetime
from .indicators import indicators
from .scoring import scoring
from ..config.settings import settings

class SignalGenerator:
    def __init__(self):
        self.signals_history = []
    
    def analyze_symbol(self, symbol_data):
        """آنالیز کامل یک نماد و تولید سیگنال"""
        signals = []
        
        for timeframe, data in symbol_data.items():
            if not data:
                continue
            
            # استفاده از اولین صرافی موجود
            exchange_name = list(data.keys())[0]
            df = data[exchange_name]
            
            if len(df) < 100:
                continue
            
            # محاسبه اندیکاتورها
            df = indicators.calculate_all_indicators(df)
            
            # بررسی سیگنال LONG
            long_signal = self._check_long_signal(df, timeframe)
            if long_signal:
                signals.append(long_signal)
            
            # بررسی سیگنال SHORT
            short_signal = self._check_short_signal(df, timeframe)
            if short_signal:
                signals.append(short_signal)
        
        return signals
    
    def _check_long_signal(self, df, timeframe):
        """بررسی شرایط LONG"""
        current = df.iloc[-1]
        prev = df.iloc[-2]
        
        # شرایط اجباری
        if not (current['ema_8'] > current['ema_21'] > current['ema_100']):
            return None
        
        if current['rsi'] > 45:  # RSI نباید خیلی بالا باشد
            return None
        
        if current['adx'] < 20:  # ADX باید نشان‌دهنده روند باشد
            return None
        
        # محاسبه امتیاز
        score = scoring.calculate_total_score(df, "LONG")
        
        if score >= settings.MIN_SCORE:
            return self._create_signal_data(df, "LONG", score, timeframe)
        
        return None
    
    def _check_short_signal(self, df, timeframe):
        """بررسی شرایط SHORT"""
        current = df.iloc[-1]
        prev = df.iloc[-2]
        
        # شرایط اجباری
        if not (current['ema_8'] < current['ema_21'] < current['ema_100']):
            return None
        
        if current['rsi'] < 55:  # RSI نباید خیلی پایین باشد
            return None
        
        if current['adx'] < 20:  # ADX باید نشان‌دهنده روند باشد
            return None
        
        # محاسبه امتیاز
        score = scoring.calculate_total_score(df, "SHORT")
        
        if score >= settings.MIN_SCORE:
            return self._create_signal_data(df, "SHORT", score, timeframe)
        
        return None
    
    def _create_signal_data(self, df, signal_type, score, timeframe):
        """ایجاد دیکشنری سیگنال"""
        current = df.iloc[-1]
        atr = current['atr']
        price = current['close']
        
        # محاسبه نقاط ورود و خروج
        if signal_type == "LONG":
            entry = price
            stop_loss = price - (atr * 1.8)
            take_profits = [
                price + (atr * 2.5),
                price + (atr * 4),
                price + (atr * 6)
            ]
        else:  # SHORT
            entry = price
            stop_loss = price + (atr * 1.8)
            take_profits = [
                price - (atr * 2.5),
                price - (atr * 4),
                price - (atr * 6)
            ]
        
        return {
            'symbol': 'SYMBOL',  # از داده اصلی گرفته شود
            'type': signal_type,
            'score': score,
            'timeframe': timeframe,
            'entry': round(entry, 4),
            'stop_loss': round(stop_loss, 4),
            'tp1': round(take_profits[0], 4),
            'tp2': round(take_profits[1], 4),
            'tp3': round(take_profits[2], 4),
            'rsi': round(current['rsi'], 2),
            'adx': round(current['adx'], 2),
            'atr': round(current['atr'], 6),
            'volume_ratio': round(current['volume_ratio'], 2),
            'timestamp': datetime.now().isoformat()
        }

signal_generator = SignalGenerator()
