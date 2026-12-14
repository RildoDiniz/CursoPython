"""
Análise de Perfil de Clientes — projeto de portfólio.

ATENÇÃO: os dados em data/clientes_exemplo.csv são FICTÍCIOS, gerados
apenas para demonstrar a análise. Não são clientes reais de nenhuma empresa.

Pergunta de negócio:
    Quem são os clientes e o número de filhos tem relação com o salário?

O que o script faz:
    1. Lê data/clientes_exemplo.csv (caminho relativo).
    2. Calcula estatísticas descritivas.
    3. Gera e salva os gráficos em graficos/ (PNG e SVG).
    4. Imprime os achados no terminal.

Como rodar:
    python -m venv .venv
    # Windows: .venv\\Scripts\\activate
    # Linux/macOS: source .venv/bin/activate
    pip install -r requirements.txt
    python analise_clientes.py
"""
import matplotlib

matplotlib.use("Agg")  # sem janela: salva os gráficos em arquivo

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

BASE = Path(__file__).resolve().parent
CAMINHO_DADOS = BASE / "data" / "clientes_exemplo.csv"
PASTA_GRAFICOS = BASE / "graficos"
PASTA_GRAFICOS.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid")


def main() -> None:
    df = pd.read_csv(CAMINHO_DADOS)

    # --- Estatísticas descritivas ---
    print(f"Registros analisados: {len(df)}")
    print("\nIdade:")
    print(f"  média: {df['idade'].mean():.1f} anos")
    print(f"  mediana: {df['idade'].median():.0f} anos")
    print(f"  mínima: {df['idade'].min()} anos | máxima: {df['idade'].max()} anos")
    print("\nSalário (R$):")
    print(f"  média: {df['salario'].mean():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print(f"  mediana: {df['salario'].median():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print(f"  mínimo: {df['salario'].min():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print(f"  máximo: {df['salario'].max():,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print("\nNúmero de filhos:")
    print(f"  média: {df['numero_filhos'].mean():.2f}")
    print(f"  mediana: {df['numero_filhos'].median():.0f}")
    print(df["numero_filhos"].value_counts().sort_index().to_string())
    print("\nCorrelações (Pearson):")
    print(f"  filhos x salário: {df['numero_filhos'].corr(df['salario']):.3f}")
    print(f"  idade x salário: {df['idade'].corr(df['salario']):.3f}")
    print(f"  idade x filhos: {df['idade'].corr(df['numero_filhos']):.3f}")

    # --- 1. Histograma: distribuição das idades ---
    plt.figure(figsize=(8, 6))
    plt.hist(df["idade"], bins=15, color="skyblue", edgecolor="black")
    plt.title("Distribuição das idades dos clientes (dados de exemplo)", fontsize=14)
    plt.xlabel("Idade", fontsize=12)
    plt.ylabel("Frequência", fontsize=12)
    plt.tight_layout()
    plt.savefig(PASTA_GRAFICOS / "histograma_idade.png", dpi=150)
    plt.savefig(PASTA_GRAFICOS / "histograma_idade.svg")
    plt.close()

    # --- 2. Dispersão: número de filhos x salário ---
    plt.figure(figsize=(8, 6))
    sns.scatterplot(x="numero_filhos", y="salario", data=df, color="blue", alpha=0.6)
    plt.title("Número de filhos x salário (dados de exemplo)", fontsize=14)
    plt.xlabel("Número de filhos", fontsize=12)
    plt.ylabel("Salário (R$)", fontsize=12)
    plt.tight_layout()
    plt.savefig(PASTA_GRAFICOS / "dispersao_filhos_salario.png", dpi=150)
    plt.savefig(PASTA_GRAFICOS / "dispersao_filhos_salario.svg")
    plt.close()

    # --- 3. Mapa de calor: correlações entre as variáveis numéricas ---
    correlacoes = df[["idade", "numero_filhos", "salario"]].corr()
    plt.figure(figsize=(7, 5))
    sns.heatmap(correlacoes, annot=True, cmap="coolwarm", fmt=".2f", vmin=-1, vmax=1)
    plt.title("Mapa de calor de correlações (dados de exemplo)", fontsize=14)
    plt.tight_layout()
    plt.savefig(PASTA_GRAFICOS / "mapa_calor_correlacoes.png", dpi=150)
    plt.savefig(PASTA_GRAFICOS / "mapa_calor_correlacoes.svg")
    plt.close()

    print("\nGráficos salvos em graficos/:")
    for arquivo in sorted(PASTA_GRAFICOS.glob("*.png")):
        print(f"  - {arquivo.name}")


if __name__ == "__main__":
    main()
