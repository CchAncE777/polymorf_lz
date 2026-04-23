import pandas as pd

class Oplata(): 

    def __init__(self): 
        self._df_var3 = pd.read_csv('var3.csv')

    def more_1000(self):
        more = self._df_var3[self._df_var3['Сумма операции'] > 1000.00]
        more.to_csv('mor_1000.csv', index = False, encoding = 'UTF-8')
        return more
    
    def new_more_1000(self):
        s = self._df_var3.drop_duplicates()
        more = s[s['Сумма операции'] > 1000.00]
        more.to_csv('mor_1000.csv', index = False, encoding = 'UTF-8')
        return more

    def less_1000(self):
        less = self._df_var3[self._df_var3['Сумма операции'] < 1000.00]
        less.to_csv('les_1000.csv', index = False, encoding = 'UTF-8')
        return less
    
    def new_less_1000(self):
        s = self._df_var3.drop_duplicates()
        less = s[s['Сумма операции'] < 1000.00]
        less.to_csv('les_1000.csv', index = False, encoding = 'UTF-8')
        return less
    
    def __invert__ (self):
        self._df_var3.drop_duplicates()
        print(f'Количество удаленных дубликатов: {self._df_var3.duplicated().sum() }')

    def new_var(self):
        s = self._df_var3.drop_duplicates()
        return s