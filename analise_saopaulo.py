import pandas as pd
from pathlib import Path

data = pd.read_excel('dados/Crimes Violentos SP 2025.xlsx')
data = data[['Natureza', 'Total']]
data['Total'] = pd.to_numeric(data['Total'], errors='coerce').astype(int)
data.sort_values(by='Total', ascending=False, inplace=True)
print(data)

save_path = Path('analises/sp')
save_path.mkdir(parents=True, exist_ok=True)

data.to_excel('analises/sp/crimes_violentos_2025.xlsx')