import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel('50_Startupss.csv.xlsx')

# Sütun isimlerindeki boşlukları temizleme
data.columns = data.columns.str.strip()

plt.figure(figsize=(10, 6)) # Tablo boyutunu ayarlar

# Scatter Plot (Dağılım Grafiği) Oluşturma
# x ekseni: R&D Spend (Ar-Ge Harcaması)
# y ekseni: Profit (Kâr)
# alpha=0.7 -> Noktaların şeffaflığı (üst üste binenleri görmek için)
plt.scatter(data['R&D Spend'], data['Profit'], color='blue', alpha=0.7)

# Grafiğe Başlık ve Etiket Ekleme
plt.title('Ar-Ge Harcamaları ve Kâr Arasındaki İlişki', fontsize=14)
plt.xlabel('Ar-Ge Harcaması (R&D Spend)', fontsize=12)
plt.ylabel('Kâr (Profit)', fontsize=12)

# Arka plana ızgara ekle (Okumayı kolaylaştırır)
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()