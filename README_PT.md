# Análise de Violência Criminal

Este projeto analisa dados estatísticos de crimes violentos nos estados do Ceará e São Paulo, Brasil.

## Estrutura do Projeto

```
violencia-ceara/
├── analises/                    # Arquivos de análise processados
│   ├── crimes_violentos_2009_a_2025.xlsx
│   ├── crimes_violentos_2026.xlsx
│   └── sp/
│       └── crimes_violentos_2025.xlsx
├── dados/                       # Dados brutos
│   ├── CVLI_2009_a_2025.xlsx
│   ├── CVLI_2026.xlsx
│   └── Crimes Violentos SP 2025.xlsx
├── analise_ceara.py            # Script de análise para o Ceará
└── analise_saopaulo.py         # Script de análise para São Paulo
```

## Scripts Disponíveis

### analise_ceara.py
- **Objetivo:** Analisar dados de crimes violentos no Ceará (2009-2025)
- **Dados:** CVLI (Crimes Violentos Letais Intencionais)
- **Saída:** Contagem de mortes por município
- **Arquivo gerado:** `analises/crimes_violentos_2009_a_2025.xlsx`

### analise_saopaulo.py
- **Objetivo:** Analisar dados de crimes violentos em São Paulo (2025)
- **Dados:** Natureza dos crimes e totais
- **Saída:** Relação de tipos de crimes ordenados por quantidade
- **Arquivo gerado:** `analises/sp/crimes_violentos_2025.xlsx`

## Pré-requisitos

Python 3.x com as seguintes bibliotecas:
```bash
pip install pandas openpyxl
```

## Uso

Execute os scripts diretamente com Python:

```bash
# Análise do Ceará
python analise_ceara.py

# Análise de São Paulo
python analise_saopaulo.py
```

## Formato dos Dados

### Dados de Entrada
- **CVLI_2009_a_2025.xlsx:** Contém dados históricos de crimes violentos letais intencionais no Ceará
- **Crimes Violentos SP 2025.xlsx:** Contém dados de crimes violentos em São Paulo

### Estrutura dos Arquivos de Análise
- **Ceará:** Contagem de mortes por município
- **São Paulo:** Tipos de crimes com totais ordenados por quantidade

## Licença

Este projeto é para fins de estudo e análise de dados públicos.