import os
import random

# -----------------------------
# Configurações
# -----------------------------

# Quantidade de itens
NUM_ITEMS = [10, 15, 20, 25, 30, 35, 40, 50, 80, 100, 120, 150, 200, 230]

# Capacidades da mochila
CAPACITIES = [100, 150, 200, 300, 400, 500, 600, 700, 800, 900, 1000]

# Número de instâncias por combinação
INSTANCES_PER_CASE = 10

# Intervalos dos atributos dos itens
MIN_WEIGHT = 1
MAX_WEIGHT = 100

MIN_VOLUME = 1
MAX_VOLUME = 100

MIN_VALUE = 10
MAX_VALUE = 175

# Pasta onde os arquivos serão salvos
OUTPUT_FOLDER = "data"

# Seed para reproduzir os testes
random.seed(42)

# -----------------------------
# Criação da pasta
# -----------------------------

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# -----------------------------
# Geração das instâncias
# -----------------------------

total = 0

for n_items in NUM_ITEMS:

    for capacity in CAPACITIES:

        W = capacity
        V = capacity

        for instance in range(1, INSTANCES_PER_CASE + 1):

            filename = (
                f"knapsack_n{n_items}"
                f"_w{W}"
                f"_v{V}"
                f"_i{instance}.txt"
            )

            path = os.path.join(OUTPUT_FOLDER, filename)

            with open(path, "w") as f:

                # primeira linha
                f.write(f"{W}\t{V}\n")

                # itens
                for _ in range(n_items):

                    weight = random.randint(MIN_WEIGHT, MAX_WEIGHT)
                    volume = random.randint(MIN_VOLUME, MAX_VOLUME)
                    value = random.randint(MIN_VALUE, MAX_VALUE)

                    f.write(
                        f"{weight}\t{volume}\t{value}\n"
                    )

            total += 1

print(f"{total} instâncias geradas com sucesso!")
print(f"Arquivos salvos em: {OUTPUT_FOLDER}")