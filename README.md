# Sales Data Analyzer 

Projeto em Python para análise de dados de vendas a partir de um arquivo CSV, gerando um relatório em texto com estatísticas gerais e por categoria.

## Funcionalidades

- Leitura de dados de vendas a partir de arquivo `.csv`
- Cálculo de:
  - Total de vendas
  - Média
  - Maior e menor venda
- Análise de vendas por categoria
- Geração automática de relatório em `.txt`
- Código estruturado com função `main`

## Estrutura do Projeto
├── analyzer.py
├── data/
│ └── vendas.csv
├── relatorio.txt
└── README.md

## Formato do CSV (`vendas.csv`)

O arquivo CSV deve conter as seguintes colunas:

- `data` -> data da venda (YYYY-MM-DD)
- `produto` -> nome do produto vendido
- `categoria` -> categoria do produto
- `valor` -> valor da venda

### Exemplo:

```csv
data,produto,categoria,valor
2024-01-10,Notebook,Eletrônicos,3500.00
2024-01-12,Camiseta,Roupas,120.00
2024-01-15,Mouse,Eletrônicos,150.00