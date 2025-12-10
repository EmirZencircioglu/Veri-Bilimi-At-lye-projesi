import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel('50_Startupss.csv.xlsx')

data.columns = data.columns.str.strip()

# grafik çizimi
plt.figure(figsize=(12, 8))  #Geniş ve rahat okunur bir alan

# Karşılaştıracağımız sütunları seçiyoruz
# patch_artist=True -> Kutuların içini boyamak için
# labels -> Alt kısımdaki etiketler
plt.boxplot([data['R&D Spend'], data['Administration'], data['Marketing Spend']],
            labels=['Ar-Ge (R&D)', 'Yönetim (Admin)', 'Pazarlama (Marketing)'],
            patch_artist=True)

# Başlık ve Etiketler
plt.title('Harcama Türlerinin Karşılaştırması (Boxplot)', fontsize=15)
plt.ylabel('Harcama Miktarı (Para Birimi)', fontsize=12)

# Okumayı kolaylaştıran ızgara çizgileri
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()