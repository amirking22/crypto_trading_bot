import pandas as pd

class DataProcessor:
    def __init__(self):
        pass
    
    def merge_exchange_data(self, data_dict):
        """ادغام داده‌های دریافتی از صرافی‌های مختلف"""
        processed_data = {}
        
        for symbol, timeframes in data_dict.items():
            processed_data[symbol] = {}
            for timeframe, exchanges in timeframes.items():
                if exchanges:
                    # استفاده از داده اولین صرافی موجود
                    first_exchange = list(exchanges.keys())[0]
                    processed_data[symbol][timeframe] = exchanges[first_exchange]
        
        return processed_data

# ایجاد instance گلوبال
data_processor = DataProcessor()
