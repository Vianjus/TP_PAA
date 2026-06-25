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

make run branchBound example01.txt
make run dynamicProg example01.txt
make run backtracking example01.txt

```