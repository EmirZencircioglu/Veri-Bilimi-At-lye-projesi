import pandas as pd
import numpy as np
data = pd.read_excel('country.csv.xlsx')
#sütün aralarında ki gereksiz boşlukları kaldırma
data.columns = data.columns.str.strip()
# 3. GDP sütununu sayıya çeviriyoruz (Garanti olsun diye)
data['GDP ($ per capita)'] = pd.to_numeric(data['GDP ($ per capita)'], errors='coerce')
# 4 artan şekilde sıralama
sorted_data = data.sort_values(by='GDP ($ per capita)', ascending=True)
print(sorted_data[['Country', 'GDP ($ per capita)']].head())