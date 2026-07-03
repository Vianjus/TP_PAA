# Mochila 0-1 com Duas Restrições (C++)

Este projeto implementa e avalia empiricamente três algoritmos para resolver o **problema da mochila 0-1 sem repetição**, considerando **duas restrições**: peso e volume.

## Problema

Dada uma mochila com capacidade máxima de **peso (W)** e **volume (V)**, e um conjunto de `n` itens, cada item `i` possui:
- peso
- volume 
- valor 

O objetivo é **maximizar o valor total** dos itens selecionados, respeitando as duas restrições.

## Algoritmos Implementados

- Programação Dinâmica  
- Backtracking  
- Branch-and-Bound  

Todos os algoritmos foram implementados em **C++**.

## Entrada

Arquivo texto no formato:

## Saída

O programa informa:
- lucro máximo obtido
- itens selecionados
- tempo de execução do algoritmo

## Avaliação Experimental

- Para cada combinação de:
  - quantidade de itens
  - peso máximo (W)
  - volume máximo (V)
- São geradas **10 instâncias**
- As três abordagens são executadas sobre cada instância

Os resultados são analisados por meio de:
- gráficos de tempo de execução
- testes estatísticos para verificar empates
- análise do comportamento assintótico

## Compilação e Execução

### Para compilar (Necessário somente se não tiver compilado anteriormente)

```bash 

cd workspace
make build

```

### Para executar

```bash

make run < metodo > < nome do arquivo de entrada >

```

Exemplo:

```bash

make run branchBound knapsack_n230_w200_v500_i1.txt
make run dynamicProg napsack_n30_w1000_v100_i1.txt
make run backtracking napsack_n20_w800_v1000_i1.txt

```

## Benchmark

### Gerar Instancias

```bash

cd workspacer
python3 data/gerar_instancias.py

```

### Fazer o Benchmark

```bash

cd workspace
python3 scripts/benchmark.py

```

O benchmark executara todas as 12000 instancias para cada algoritimo

O resultado do benchmark aparecerá no arquivo results.csv


## Análise dos resultados

A análise dos resultados é feito de forma automatica.

```bash

cd workspace
python3 scripts/analize_results.py

```

Esse comando gerará a análise estatistica juntamento com os graficos a partir do resultado do benchmark