import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import friedmanchisquare

RESULTS_FILE = "results.csv"
MAX_NODES_ANALYSIS = 40
GRAPH_DIR = "graphs"
SUMMARY_FILE = "summary.csv"
FRIEDMAN_FILE = "friedman_results.csv"


def verify_correctness(df):
    print("=" * 70)
    print("VERIFICANDO CORREÇÃO")
    print("=" * 70)

    errors = 0
    groups = df.groupby(["arquivo"])

    for arquivo, group in groups:
        profits = group["profit"].unique()
        profits = [p for p in profits if pd.notna(p)]

        if len(set(profits)) > 1:
            errors += 1
            print(f"\nERRO na instância {arquivo}")

            for _, row in group.iterrows():
                print(f"{row['method']:15} lucro={row['profit']}")

    if errors == 0:
        print("Todos os algoritmos encontraram a mesma solução.\n")
    else:
        print(f"{errors} instâncias apresentaram diferenças.\n")


def generate_summary(df):
    print("=" * 70)
    print("GERANDO ESTATÍSTICAS")
    print("=" * 70)

    temp = df.copy()
    temp["time"] = pd.to_numeric(temp["time"], errors="coerce")

    summary = (
        temp
        .groupby(["n", "W", "V", "method"])
        .agg(
            media=("time", "mean"),
            mediana=("time", "median"),
            desvio=("time", "std"),
            minimo=("time", "min"),
            maximo=("time", "max")
        )
        .reset_index()
    )

    summary.to_csv(SUMMARY_FILE, index=False)
    print(summary)
    print(f"\nResumo salvo em {SUMMARY_FILE}\n")


def friedman_tests(df):
    print("=" * 70)
    print("TESTES DE FRIEDMAN")
    print("=" * 70)

    temp = df.copy()
    temp["time"] = pd.to_numeric(temp["time"], errors="coerce")
    results = []

    combinations = (
        temp[["n", "W", "V"]]
        .drop_duplicates()
        .values
    )

    for n, W, V in combinations:
        subset = temp[
            (temp["n"] == n) &
            (temp["W"] == W) &
            (temp["V"] == V)
        ]

        dp = subset[subset["method"] == "dynamicProg"]["time"].dropna().tolist()
        bt = subset[subset["method"] == "backtracking"]["time"].dropna().tolist()
        bb = subset[subset["method"] == "branchBound"]["time"].dropna().tolist()

        if len(dp) == len(bt) == len(bb) and len(dp) >= 2:
            stat, p = friedmanchisquare(dp, bt, bb)

            results.append({
                "n": n,
                "W": W,
                "V": V,
                "statistic": stat,
                "p_value": p
            })

            print(f"n={n:3} W={W:3} V={V:3} p={p:.6f}")

    pd.DataFrame(results).to_csv(FRIEDMAN_FILE, index=False)
    print(f"\nResultados salvos em {FRIEDMAN_FILE}\n")




def generate_3d_graphs(df):
    print("=" * 70)
    print("GERANDO GRÁFICOS 3D (EIXOS: W, V, TEMPO)")
    print("=" * 70)

    os.makedirs(GRAPH_DIR, exist_ok=True)
    temp = df.copy()
    temp["time"] = pd.to_numeric(temp["time"], errors="coerce")

    # Filtra apenas os registros que possuem tempos válidos
    temp = temp.dropna(subset=["time"])

    # Agrupa por Método e N únicos para gerar um gráfico para cada cenário
    for method in temp["method"].unique():
        method_df = temp[temp["method"] == method]
        
        for n_val in sorted(method_df["n"].unique()):
            subset = method_df[method_df["n"] == n_val]
            
            # Agrupa as 10 instâncias de mesma configuração (n, W, V) calculando a média
            data = subset.groupby(["W", "V"])["time"].mean().reset_index()

            # Evita plotar gráficos vazios ou com menos de 2 pontos
            if len(data) < 2:
                continue

            fig = plt.figure(figsize=(10, 8))
            ax = fig.add_subplot(111, projection='3d')
            
            # Gráfico de dispersão 3D
            sc = ax.scatter(
                data["W"], 
                data["V"], 
                data["time"], 
                c=data["time"], 
                cmap='coolwarm', 
                marker='o',
                s=60,
                alpha=0.9,
                edgecolors='black',
                linewidths=0.5
            )

            # Rótulos e Título do Gráfico
            ax.set_title(f"Espaço de Estados vs. Tempo\nAlgoritmo: {method} | Itens (n) = {n_val}", fontsize=12, fontweight='bold')
            ax.set_xlabel("Capacidade de Peso (W)", fontsize=10)
            ax.set_ylabel("Capacidade de Volume (V)", fontsize=10)
            ax.set_zlabel("Tempo Médio (s)", fontsize=10)
            
            # Adiciona barra lateral de temperatura de cor
            fig.colorbar(sc, ax=ax, label="Tempo Médio (s)", pad=0.1)

            # Ajusta os ângulos de visualização da câmera 3D para melhorar a perspectiva
            ax.view_init(elev=20, azim=45)

            plt.tight_layout()
            filename = os.path.join(GRAPH_DIR, f"3d_{method}_n{n_val}.png")
            plt.savefig(filename, dpi=300)
            plt.close()
            print(filename)
    print()


def main():
    if not os.path.exists(RESULTS_FILE):
        print("Arquivo results.csv não encontrado.")
        return

    df = pd.read_csv(RESULTS_FILE)

    verify_correctness(df)
    generate_summary(df)
    friedman_tests(df)
    generate_3d_graphs(df) 

    print("=" * 70)
    print("ANÁLISE FINALIZADA")
    print("=" * 70)


if __name__ == "__main__":
    main()
