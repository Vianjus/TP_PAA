import subprocess
import os
import csv
import re

# Métodos implementados
METHODS = [
    "dynamicProg",
    "backtracking",
    "branchBound"
]

DATA_DIR = "data"
RESULTS_FILE = "results.csv"


def run_method(method, input_file):
    """
    Executa um algoritmo e retorna os resultados.
    """

    cmd = ["make", "run", method, input_file]

    try:

        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=1800          # 30 minutos
        )

        output = result.stdout

        profit = re.search(r"Maximum profit:\s*([\d.]+)", output)
        exec_time = re.search(r"Execution time:\s*([\d.]+)", output)
        nodes = re.search(r"Nodes visited:\s*(\d+)", output)

        return {
            "method": method,
            "profit": float(profit.group(1)) if profit else None,
            "time": float(exec_time.group(1)) if exec_time else None,
            "nodes": int(nodes.group(1)) if nodes else None
        }

    except subprocess.TimeoutExpired:

        return {
            "method": method,
            "profit": None,
            "time": None,
            "nodes": None
        }


def extract_parameters(filename):
    """
    Extrai os parâmetros do nome do arquivo.

    Exemplo:
    knapsack_n40_w100_v100_i7.txt
    """

    m = re.search(
        r"n(\d+)_w(\d+)_v(\d+)_i(\d+)",
        filename
    )

    if not m:
        raise ValueError(f"Nome inválido: {filename}")

    return (
        int(m.group(1)),   # n
        int(m.group(2)),   # W
        int(m.group(3)),   # V
        int(m.group(4))    # instância
    )


def discover_instances():

    instances = []

    for _, _, files in os.walk(DATA_DIR):

        for file in files:

            if file.endswith(".txt"):
                instances.append(file)

    instances.sort(key=lambda x: extract_parameters(x))

    return instances


def main():

    instances = discover_instances()

    print(f"{len(instances)} instâncias encontradas.\n")

    with open(RESULTS_FILE, "w", newline="") as csvfile:

        fieldnames = [
            "arquivo",
            "instancia",
            "n",
            "W",
            "V",
            "method",
            "profit",
            "time",
            "nodes"
        ]

        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()

        for arquivo in instances:

            n, w, v, instancia = extract_parameters(arquivo)

            print(f"\n==============================")
            print(f"Arquivo: {arquivo}")
            print(f"==============================")

            profits = {}

            for method in METHODS:

                # Pula a execução do backtracking se n > 40
                if method == "backtracking" and n > 40:
                    print(f"Pulando {method} (n = {n} > 40)...")
                    writer.writerow({
                        "arquivo": arquivo,
                        "instancia": instancia,
                        "n": n,
                        "W": w,
                        "V": v,
                        "method": method,
                        "profit": None,
                        "time": None,
                        "nodes": None
                    })
                    continue

                print(f"Executando {method}...")

                res = run_method(method, arquivo)

                profits[method] = res["profit"]

                writer.writerow({
                    "arquivo": arquivo,
                    "instancia": instancia,
                    "n": n,
                    "W": w,
                    "V": v,
                    "method": method,
                    "profit": res["profit"],
                    "time": res["time"],
                    "nodes": res["nodes"]
                })

            # Verifica se todos encontraram o mesmo lucro
            valores = [
                p for p in profits.values()
                if p is not None
            ]

            if len(set(valores)) > 1:

                print("\nERRO: resultados diferentes!")

                for metodo, lucro in profits.items():
                    print(f"{metodo:15} -> {lucro}")

                print()

    print("\n===================================")
    print(f"Resultados salvos em {RESULTS_FILE}")
    print("===================================")


if __name__ == "__main__":
    main()
