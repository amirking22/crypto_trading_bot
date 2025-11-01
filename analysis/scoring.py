class SignalScoring:
    @staticmethod
    def calculate_trend_score(df):
        """امتیازدهی روند"""
        score = 0
        
        # ترتیب EMA ها (40 امتیاز)
        if df['ema_8'].iloc[-1] > df['ema_21'].iloc[-1] > df['ema_100'].iloc[-1]:
            score += 40  # روند صعودی قوی
        elif df['ema_8'].iloc[-1] < df['ema_21'].iloc[-1] < df['ema_100'].iloc[-1]:
            score += 40  # روند نزولی قوی
        else:
            score += 10  # روند خنثی
        
        # قدرت روند با ADX (20 امتیاز)
        if df['adx'].iloc[-1] > 30:
            score += 20
        elif df['adx'].iloc[-1] > 25:
            score += 15
        elif df['adx'].iloc[-1] > 20:
            score += 10
        
        return score
    
    @staticmethod
    def calculate_momentum_score(df):
        """امتیازدهی مومنتوم"""
        score = 0
        current_rsi = df['rsi'].iloc[-1]
        
        # RSI برای موقعیت‌های مختلف (30 امتیاز)
        if current_rsi < 35:
            score += 30  # اشباع فروش در روند صعودی
        elif current_rsi > 65:
            score += 30  # اشباع خرید در روند نزولی
        elif 40 < current_rsi < 60:
            score += 10  # منطقه خنثی
        
        return score
    
    @staticmethod
    def calculate_volume_score(df):
        """امتیازدهی حجم"""
        score = 0
        volume_ratio = df['volume_ratio'].iloc[-1]
        
        # تایید حجم (20 امتیاز)
        if volume_ratio > 2.0:
            score += 20
        elif volume_ratio > 1.5:
            score += 15
        elif volume_ratio > 1.2:
            score += 10
        
        return score
    
    @staticmethod
    def calculate_price_action_score(df):
        """امتیازدهی پرایس اکشن"""
        score = 0
        
        # شکست سطوح (10 امتیاز)
        if df['breakout'].iloc[-1]:
            score += 10
        elif df['breakdown'].iloc[-1]:
            score += 10
        
        # موقعیت نسبت به میانگین‌ها (10 امتیاز)
        if df['close'].iloc[-1] > df['ema_21'].iloc[-1]:
            score += 5
        if df['close'].iloc[-1] > df['ema_100'].iloc[-1]:
            score += 5
        
        return score
    
    @staticmethod
    def calculate_total_score(df, signal_type):
        """محاسبه امتیاز کل"""
        trend_score = SignalScoring.calculate_trend_score(df)
        momentum_score = SignalScoring.calculate_momentum_score(df)
        volume_score = SignalScoring.calculate_volume_score(df)
        price_action_score = SignalScoring.calculate_price_action_score(df)
        
        total_score = trend_score + momentum_score + volume_score + price_action_score
        
        # تنظیم نهایی بر اساس نوع سیگنال
        if signal_type == "LONG" and not (df['ema_8'].iloc[-1] > df['ema_21'].iloc[-1] > df['ema_100'].iloc[-1]):
            total_score -= 20  # جریمه برای عدم هماهنگی روند
        
        elif signal_type == "SHORT" and not (df['ema_8'].iloc[-1] < df['ema_21'].iloc[-1] < df['ema_100'].iloc[-1]):
            total_score -= 20  # جریمه برای عدم هماهنگی روند
        
        return max(0, min(100, total_score))

scoring = SignalScoring()
