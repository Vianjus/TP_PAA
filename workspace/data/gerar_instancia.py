import os
import random

# -----------------------------
# Configurações
# -----------------------------

# Quantidade de itens
NUM_ITEMS = [10, 15, 20, 30, 40, 50, 80, 100, 120, 150, 200, 230]

# Capacidades da mochila (agora separadas para Peso e Volume para permitir a variação)
CAPACITIES_W = [100, 150, 200, 300, 400, 500, 600, 700, 800, 1000]
CAPACITIES_V = [100, 150, 200, 300, 400, 500, 600, 700, 800, 900, 1000]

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
    for w_capacity in CAPACITIES_W:
        for v_capacity in CAPACITIES_V:
            
            W = w_capacity
            V = v_capacity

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

                        f.write(f"{weight}\t{volume}\t{value}\n")

                total += 1

print(f"{total} instâncias geradas com sucesso!")
print(f"Arquivos salvos em: {OUTPUT_FOLDER}")