import pandas as pd
import numpy as np
data = pd.read_excel('country.csv.xlsx')

#Sütun isimlerindeki boşlukları temizle
data.columns = data.columns.str.strip()

# sayıya çevirme
data['GDP ($ per capita)'] = pd.to_numeric(data['GDP ($ per capita)'], errors='coerce')

# filtreleme(10.000 Doların Üzeri)
zengin_ulkeler = data[data['GDP ($ per capita)'] > 10000]

# sıralama ve gösterme
sonuc = zengin_ulkeler.sort_values(by='GDP ($ per capita)', ascending=False)

# Sadece Ülke ve Gelir sütununu yazdır
print(sonuc[['Country', 'GDP ($ per capita)']])