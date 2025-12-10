import pandas as pd
import numpy as np
data = pd.read_excel('country.csv.xlsx')
#Boşluk silme ve Sayıya çevirme
data.columns = data.columns.str.strip()
data['Population'] = pd.to_numeric(data['Population'], errors='coerce')

# Sayı format
pd.options.display.float_format = '{:,.0f}'.format

# filtreleme ve sıralama
sonuc = data[data['Population'] > 10000000].sort_values(by='Population', ascending=False)

# gereksiz sütunları kaldırma
temiz_tablo = sonuc[['Country', 'Population']]

# Sonucu yazdır
print(temiz_tablo.head(20)) # İlk 20 ülke