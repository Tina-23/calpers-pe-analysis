import pandas as pd 

class DataCleaner:
    Money_cols = ["Capital Committed", "Cash In", "Cash Out", "Cash Out &  Remaining Value"]

    def __init__(self, raw: pd.DataFrame):
        self.raw = raw.copy()

    def rename_columns(self) -> 'DataCleaner':
        return self 
    
    def parse_money(self) -> 'DataCleaner':
        for col in self.Money_cols:
            self.raw[col] = self.raw[col].str.replace(r"[$,]", "", regex=True).astype(float)
        return self