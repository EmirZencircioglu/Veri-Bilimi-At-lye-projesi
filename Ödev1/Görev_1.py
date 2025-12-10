import pandas as pd
import numpy as np
data = pd.read_excel('country.csv.xlsx')

#Sütun isimlerinin başında/sonunda görünmez boşluklar temizleme
data.columns = data.columns.str.strip()

data['Population'] = pd.to_numeric(data['Population'], errors='coerce')
pd.options.display.float_format = '{:,.0f}'.format
#Nüfusa göre AZALAN sırada sıralama
sorted_data = data.sort_values(by='Population', ascending=False)


print(sorted_data[['Country', 'Population']].head())