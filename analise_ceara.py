import pandas as pd
from pathlib import Path

data = pd.read_excel('dados/CVLI_2009_a_2025.xlsx')
data_by_municipality = data.sort_values(by='Município', ascending=False)

crime_counts_by_municipality = data_by_municipality['Município'].value_counts()
crime_counts_by_municipality.rename('Mortes', inplace=True)

print(crime_counts_by_municipality)

save_path = Path('analises/ceara')
save_path.mkdir(parents=True, exist_ok=True)

crime_counts_by_municipality.to_excel('analises/ceara/crimes_violentos_2009_a_2025.xlsx')