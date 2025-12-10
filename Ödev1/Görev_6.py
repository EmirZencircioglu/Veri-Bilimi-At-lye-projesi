import pandas as pd
import numpy as np
data = pd.read_excel('country.csv.xlsx')

# Sütun isimlerindeki boşlukları temizleme
data.columns = data.columns.str.strip()

# Virgülleri noktaya çevirip sayıya dönüştürüyoruz.
data['Pop. Density (per sq. mi.)'] = (
    data['Pop. Density (per sq. mi.)']
    .astype(str)                  # Önce metne çevir
    .str.replace(',', '.')        # Virgülü nokta yap
)
data['Pop. Density (per sq. mi.)'] = pd.to_numeric(data['Pop. Density (per sq. mi.)'], errors='coerce')

# Sıralama ve ilk 10 ülkeyi alma
# by='Pop. Density (per sq. mi.)' Nüfus yoğunluğuna göre
# ascending=False  Büyükten küçüğe (En yoğun en üstte)
# head(10)   İlk 10 ülkeyi al
top10_density = data.sort_values(by='Pop. Density (per sq. mi.)', ascending=False).head(10)

# 5. Sonucu Yazdır (Sadece Ülke ve Yoğunluk)
print(top10_density[['Country', 'Pop. Density (per sq. mi.)']])