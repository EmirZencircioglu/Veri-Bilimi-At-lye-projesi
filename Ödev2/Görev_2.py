import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel('50_Startupss.csv.xlsx')

#Sütun isimlerindeki boşlukları temizle
data.columns = data.columns.str.strip()

# GRAFİK ÇİZİMİ (Yönetim vs Kâr)
plt.figure(figsize=(10, 6))

# Scatter Plot
# x: Administration (Yönetim Harcamaları)
# y: Profit (Kâr)
plt.scatter(data['Administration'], data['Profit'], color='red', alpha=0.7)

# Başlık ve Etiketler
plt.title('Yönetim Harcamaları ve Kâr Arasındaki İlişki', fontsize=14)
plt.xlabel('Yönetim Harcamaları (Administration)', fontsize=12)
plt.ylabel('Kâr (Profit)', fontsize=12)

# Izgara çizgileri
plt.grid(True, linestyle='--', alpha=0.5)

plt.show()