# Análise de Perfil de Clientes

> ⚠️ **Dados fictícios de exemplo.** A base `data/clientes_exemplo.csv` foi gerada
> artificialmente (seed 42, 200 linhas) apenas para demonstrar esta análise.
> **Não são clientes reais de nenhuma empresa** e nenhum resultado aqui
> descreve clientes de verdade.

## Pergunta de negócio

Quem são os clientes e o número de filhos tem relação com o salário?

## O que foi feito

- Leitura e descrição da base de exemplo com pandas.
- Distribuição das idades (histograma).
- Relação entre número de filhos e salário (dispersão).
- Correlações entre idade, número de filhos e salário (mapa de calor).

## Como rodar

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python analise_clientes.py
```

Os gráficos são salvos em `graficos/` em PNG e SVG.

## Dados

- Arquivo: `data/clientes_exemplo.csv` — 200 linhas, dados fictícios.
- Colunas:
  - `idade` — idade em anos (18 a 70).
  - `numero_filhos` — número de filhos (0 a 4).
  - `salario` — salário mensal em R$ (1.500,00 a 6.992,21).

## Resultados (calculados da base de exemplo)

- **Idade:** média de 37,7 anos e mediana de 37 anos, variando de 18 a 70 anos.
- **Salário:** média de R$ 3.695,82 e mediana de R$ 3.747,56, variando de R$ 1.500,00 a R$ 6.992,21.
- **Número de filhos:** média de 1,18 e mediana de 1. Distribuição: 0 filhos — 69 pessoas (34,5%); 1 filho — 61 (30,5%); 2 filhos — 42 (21,0%); 3 filhos — 22 (11,0%); 4 filhos — 6 (3,0%).
- **Salário médio por número de filhos:** 0 filhos — R$ 3.865,93; 1 filho — R$ 3.498,08; 2 filhos — R$ 3.761,20; 3 filhos — R$ 3.657,66; 4 filhos — R$ 3.432,11. Não há um padrão de subida ou descida.
- **Correlação (Pearson) entre número de filhos e salário: -0,058** — praticamente nula.
- **Correlação entre idade e salário: 0,197** — fraca e positiva.
- **Correlação entre idade e número de filhos: -0,018** — praticamente nula.

### Distribuição das idades

![Distribuição das idades](graficos/histograma_idade.svg)

### Número de filhos x salário

![Número de filhos x salário](graficos/dispersao_filhos_salario.svg)

### Mapa de calor de correlações

![Mapa de calor de correlações](graficos/mapa_calor_correlacoes.svg)

## Conclusão

Nos dados de exemplo, o número de filhos **não tem relação relevante com o salário**:
a correlação é de -0,058 e o salário médio varia sem padrão entre os grupos de
0 a 4 filhos. A idade tem apenas uma relação fraca com o salário (correlação
0,197). Como a base é fictícia e pequena (200 linhas), essa conclusão vale
para este exemplo — com dados reais, o mesmo roteiro de análise poderia ser
aplicado para verificar se o padrão se mantém.

## Tecnologias

Python, pandas, matplotlib e seaborn.
