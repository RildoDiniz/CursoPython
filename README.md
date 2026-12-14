# CursoPython

Exercícios de Python para Ciência de Dados do curso da EBAC — análise e visualização de dados com pandas, matplotlib, seaborn, plotly e scikit-learn.

## Scripts

- `analise_pacientes_semantix.py` — Análise de pacientes (projeto Semantix): pré-processamento, visualização, PCA, clustering com K-Means e regressão com Random Forest para prever satisfação.
- `modulo_13_precos_descontos.py` — Análise de preços e descontos por categoria e marca: média, mediana, desvio padrão, boxplot e gráfico interativo.
- `visualizacao_dados_clientes.py` — Visualização de dados de clientes: distribuição de idades, relação entre número de filhos e salário e mapa de calor de correlações.

## Como rodar

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python visualizacao_dados_clientes.py
```

> Os arquivos de dados originais não estão no repositório; os scripts esperam os CSVs em `data/`:
> `data/patients.csv`, `data/MOD13.csv` e `data/clientes.csv`.
> Colunas esperadas: `patients.csv` (arrival_date, departure_date, service, name, satisfaction, age), `MOD13.csv` (Categoria, Preco_Normal, Desconto, Marca) e `clientes.csv` (idade, numero_filhos, salario).
> Observação: `analise_pacientes_semantix.py` usa `display()`, do IPython — rode-o de preferência em Jupyter Notebook ou Google Colab.

## Projeto de portfólio

Projeto de portfólio a partir deste curso: Análise de Perfil de Clientes — https://github.com/RildoDiniz/analise-perfil-clientes
Análise de Pacientes — Semantix — https://github.com/RildoDiniz/analise-pacientes-semantix
Análise de Preços e Descontos — https://github.com/RildoDiniz/analise-precos-descontos
