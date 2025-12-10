import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_excel('50_Startupss.csv.xlsx')

data.columns = data.columns.str.strip()

# Eyaletlere (State) göre gruplayıp, Kâr (Profit) sütununun ortalamasını (mean)
avg_profit_by_state = data.groupby('State')['Profit'].mean()

# grafik (Bar Chart - Çubuk Grafik)
plt.figure(figsize=(10, 6))

# Çubuk grafiği oluştur
# x ekseni: avg_profit_by_state.index (Eyalet İsimleri: California, Florida, New York)
# y ekseni: avg_profit_by_state.values (Ortalama Kâr Değerleri)
plt.bar(avg_profit_by_state.index, avg_profit_by_state.values, color=['orange', 'blue', 'green'])

# Başlık ve Etiketler
plt.title('Eyaletlere Göre Ortalama Kâr', fontsize=14)
plt.xlabel('Eyalet (State)', fontsize=12)
plt.ylabel('Ortalama Kâr (Average Profit)', fontsize=12)

# Değerleri daha rahat okumak için y ekseni formatını düzenleme
plt.grid(axis='y', linestyle='--', alpha=0.7)

plt.show()