import os
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import friedmanchisquare

RESULTS_FILE = "results.csv"

GRAPH_DIR = "graphs"
SUMMARY_FILE = "summary.csv"
FRIEDMAN_FILE = "friedman_results.csv"


def verify_correctness(df):
    """
    Verifica se todos os algoritmos encontraram o mesmo lucro.
    """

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

                print(
                    f"{row['method']:15}"
                    f" lucro={row['profit']}"
                )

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

        dp = subset[
            subset["method"] == "dynamicProg"
        ]["time"].dropna().tolist()

        bt = subset[
            subset["method"] == "backtracking"
        ]["time"].dropna().tolist()

        bb = subset[
            subset["method"] == "branchBound"
        ]["time"].dropna().tolist()

        if len(dp) == len(bt) == len(bb) and len(dp) >= 2:

            stat, p = friedmanchisquare(
                dp,
                bt,
                bb
            )

            results.append({
                "n": n,
                "W": W,
                "V": V,
                "statistic": stat,
                "p_value": p
            })

            print(
                f"n={n:3} "
                f"W={W:3} "
                f"V={V:3} "
                f"p={p:.6f}"
            )

    pd.DataFrame(results).to_csv(
        FRIEDMAN_FILE,
        index=False
    )

    print(f"\nResultados salvos em {FRIEDMAN_FILE}\n")


def generate_graphs(df):

    print("=" * 70)
    print("GERANDO GRÁFICOS")
    print("=" * 70)

    os.makedirs(GRAPH_DIR, exist_ok=True)

    temp = df.copy()

    temp["time"] = pd.to_numeric(temp["time"], errors="coerce")

    capacities = sorted(temp["W"].unique())

    for capacity in capacities:

        subset = temp[
            (temp["W"] == capacity) &
            (temp["V"] == capacity)
        ]

        plt.figure(figsize=(8, 5))

        for method in subset["method"].unique():

            data = (
                subset[
                    subset["method"] == method
                ]
                .groupby("n")["time"]
                .mean()
            )

            plt.plot(
                data.index,
                data.values,
                marker="o",
                label=method
            )

        plt.title(
            f"Tempo médio - W={capacity} V={capacity}"
        )

        plt.xlabel("Número de itens")

        plt.ylabel("Tempo (s)")

        plt.grid(True)

        plt.legend()

        filename = os.path.join(
            GRAPH_DIR,
            f"W{capacity}_V{capacity}.png"
        )

        plt.savefig(filename)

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

    generate_graphs(df)

    print("=" * 70)
    print("ANÁLISE FINALIZADA")
    print("=" * 70)


if __name__ == "__main__":
    main()