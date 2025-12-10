import pandas as pd
import numpy as np
data = pd.read_excel('country.csv.xlsx')

#Sütun isimlerindeki boşluklar temizleme
data.columns = data.columns.str.strip()

# Literacy (%) sütunundaki virgülleri (,) noktaya (.) çevirip sayıya dönüştürme
data['Literacy (%)'] = data['Literacy (%)'].astype(str).str.replace(',', '.')
data['Literacy (%)'] = pd.to_numeric(data['Literacy (%)'], errors='coerce')

# Sıralama ve seçme
# by='Literacy (%)' Okur-yazarlığa göre
# ascending=False Büyükten küçüğe
# head(5) Sadece ilk 5 ülkeyi al
top5_literacy = data.sort_values(by='Literacy (%)', ascending=False).head(5)

# Sonuç
print(top5_literacy[['Country', 'Literacy (%)']])