# Crime Violence Analysis

This project analyzes crime statistics data for the Brazilian states of Ceará and São Paulo.

## Project Structure

```
violencia-ceara/
├── analyses/                     # Processed analysis files
│   ├── crimes_violentos_2009_a_2025.xlsx
│   ├── crimes_violentos_2026.xlsx
│   └── sp/
│       └── crimes_violentos_2025.xlsx
├── data/                        # Raw data files
│   ├── CVLI_2009_a_2025.xlsx
│   ├── CVLI_2026.xlsx
│   └── Crimes Violentos SP 2025.xlsx
├── analise_ceara.py             # Analysis script for Ceará
└── analise_saopaulo.py          # Analysis script for São Paulo
```

## Available Scripts

### analise_ceara.py
- **Objective:** Analyze violent crime data in Ceará (2009-2025)
- **Data:** CVLI (Violent Lethal Intentional Crimes)
- **Output:** Death count by municipality
- **Generated file:** `analyses/crimes_violentos_2009_a_2025.xlsx`

### analise_saopaulo.py
- **Objective:** Analyze violent crime data in São Paulo (2025)
- **Data:** Crime types and totals
- **Output:** List of crime types sorted by quantity
- **Generated file:** `analyses/sp/crimes_violentos_2025.xlsx`

## Prerequisites

Python 3.x with the following libraries:
```bash
pip install pandas openpyxl
```

## Usage

Run the scripts directly with Python:

```bash
# Ceará analysis
python analise_ceara.py

# São Paulo analysis
python analise_saopaulo.py
```

## Data Format

### Input Data
- **CVLI_2009_a_2025.xlsx:** Contains historical data on violent lethal intentional crimes in Ceará
- **Crimes Violentos SP 2025.xlsx:** Contains violent crime data for São Paulo

### Analysis File Structure
- **Ceará:** Death count by municipality
- **São Paulo:** Crime types with totals sorted by quantity

## License

This project is for educational purposes and analysis of public data.