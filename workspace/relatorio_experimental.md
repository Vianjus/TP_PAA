# Avaliação Experimental

Este relatório apresenta os resultados experimentais obtidos para os algoritmos de Programação Dinâmica, Backtracking e Branch and Bound aplicados ao problema da Mochila 0-1 com duas restrições.

## Configuração dos experimentos

- Foram executadas 10 instâncias para cada combinação de parâmetros.
- Foram avaliados os algoritmos:
  - Programação Dinâmica
  - Backtracking
  - Branch and Bound

As métricas avaliadas foram:

- tempo de execução;
- número de nós visitados;
- lucro máximo encontrado.

## Estatísticas Descritivas

|   n |   W |   V | method       |      media |    mediana |       desvio |    minimo |    maximo |        media_nos |
|----:|----:|----:|:-------------|-----------:|-----------:|-------------:|----------:|----------:|-----------------:|
|  10 |  50 |  50 | backtracking |  6.1e-06   |  6e-06     |  9.94429e-07 |  5e-06    |  8e-06    |    598           |
|  10 |  50 |  50 | branchBound  |  1.6e-06   |  1.5e-06   |  6.99206e-07 |  1e-06    |  3e-06    |    nan           |
|  10 |  50 |  50 | dynamicProg  |  0.0001077 |  0.0001005 |  1.8379e-05  |  9.3e-05  |  0.000152 |    nan           |
|  10 | 100 | 100 | backtracking |  1.03e-05  |  1.05e-05  |  8.23273e-07 |  9e-06    |  1.1e-05  |   1811.6         |
|  10 | 100 | 100 | branchBound  |  1.7e-06   |  2e-06     |  6.74949e-07 |  1e-06    |  3e-06    |    nan           |
|  10 | 100 | 100 | dynamicProg  |  0.0002702 |  0.0002655 |  2.77921e-05 |  0.000228 |  0.000317 |    nan           |
|  10 | 150 | 150 | backtracking |  1e-05     |  1e-05     |  1.49071e-06 |  9e-06    |  1.4e-05  |   2037.8         |
|  10 | 150 | 150 | branchBound  |  9e-07     |  1e-06     |  8.75595e-07 |  0        |  3e-06    |    nan           |
|  10 | 150 | 150 | dynamicProg  |  0.0005041 |  0.0004945 |  2.9644e-05  |  0.000454 |  0.000553 |    nan           |
|  10 | 200 | 200 | backtracking |  1.01e-05  |  1e-05     |  1.44914e-06 |  9e-06    |  1.4e-05  |   2047           |
|  10 | 200 | 200 | branchBound  |  4e-07     |  0         |  5.16398e-07 |  0        |  1e-06    |    nan           |
|  10 | 200 | 200 | dynamicProg  |  0.00093   |  0.0009075 |  0.00014177  |  0.000794 |  0.001274 |    nan           |
|  15 |  50 |  50 | backtracking |  1.43e-05  |  1.4e-05   |  3.23351e-06 |  9e-06    |  1.9e-05  |   2271.8         |
|  15 |  50 |  50 | branchBound  |  3.1e-06   |  3e-06     |  1.28668e-06 |  1e-06    |  5e-06    |    nan           |
|  15 |  50 |  50 | dynamicProg  |  0.0001378 |  0.0001325 |  1.51276e-05 |  0.000122 |  0.000167 |    nan           |
|  15 | 100 | 100 | backtracking |  0.0001169 |  0.00011   |  3.16595e-05 |  7.1e-05  |  0.000165 |  30424.4         |
|  15 | 100 | 100 | branchBound  |  4.4e-06   |  2.5e-06   |  3.65756e-06 |  1e-06    |  1.2e-05  |    nan           |
|  15 | 100 | 100 | dynamicProg  |  0.0003792 |  0.0003615 |  4.41331e-05 |  0.00034  |  0.000458 |    nan           |
|  15 | 150 | 150 | backtracking |  0.000218  |  0.000214  |  4.24683e-05 |  0.000176 |  0.000329 |  56801.4         |
|  15 | 150 | 150 | branchBound  |  4.5e-06   |  4e-06     |  2.27303e-06 |  2e-06    |  9e-06    |    nan           |
|  15 | 150 | 150 | dynamicProg  |  0.0006695 |  0.0006635 |  3.49611e-05 |  0.000626 |  0.000741 |    nan           |
|  15 | 200 | 200 | backtracking |  0.0002298 |  0.0002235 |  1.88432e-05 |  0.000221 |  0.000283 |  65379           |
|  15 | 200 | 200 | branchBound  |  2.2e-06   |  2e-06     |  1.31656e-06 |  0        |  5e-06    |    nan           |
|  15 | 200 | 200 | dynamicProg  |  0.0011797 |  0.001171  |  0.000105483 |  0.00106  |  0.00136  |    nan           |
|  20 |  50 |  50 | backtracking |  4.33e-05  |  3.95e-05  |  2.03527e-05 |  1.9e-05  |  9.2e-05  |   9923.4         |
|  20 |  50 |  50 | branchBound  |  3e-06     |  3e-06     |  1.63299e-06 |  1e-06    |  6e-06    |    nan           |
|  20 |  50 |  50 | dynamicProg  |  0.0001685 |  0.0001635 |  1.47893e-05 |  0.000153 |  0.000207 |    nan           |
|  20 | 100 | 100 | backtracking |  0.0009899 |  0.0010575 |  0.000424417 |  0.000392 |  0.001756 | 267604           |
|  20 | 100 | 100 | branchBound  |  6.3e-06   |  7e-06     |  3.83116e-06 |  0        |  1.2e-05  |    nan           |
|  20 | 100 | 100 | dynamicProg  |  0.0004799 |  0.0004415 |  0.000131732 |  0.000413 |  0.000853 |    nan           |
|  20 | 150 | 150 | backtracking |  0.0044354 |  0.004254  |  0.00168435  |  0.002175 |  0.007914 |      1.18498e+06 |
|  20 | 150 | 150 | branchBound  |  1.18e-05  |  8e-06     |  1.05494e-05 |  3e-06    |  3.9e-05  |    nan           |
|  20 | 150 | 150 | dynamicProg  |  0.0009195 |  0.0008965 |  9.65393e-05 |  0.000762 |  0.001058 |    nan           |
|  20 | 200 | 200 | backtracking |  0.0064291 |  0.006691  |  0.000794321 |  0.004954 |  0.007259 |      1.83663e+06 |
|  20 | 200 | 200 | branchBound  |  1.64e-05  |  4.5e-06   |  2.13292e-05 |  3e-06    |  6.2e-05  |    nan           |
|  20 | 200 | 200 | dynamicProg  |  0.0015481 |  0.0015675 |  9.7048e-05  |  0.001405 |  0.00167  |    nan           |
|  25 |  50 |  50 | backtracking |  0.0001223 |  9.4e-05   |  7.82845e-05 |  5.1e-05  |  0.000303 |  29278.6         |
|  25 |  50 |  50 | branchBound  |  4.2e-06   |  4e-06     |  2.34758e-06 |  1e-06    |  9e-06    |    nan           |
|  25 |  50 |  50 | dynamicProg  |  0.0002014 |  0.0001985 |  1.27209e-05 |  0.000185 |  0.000226 |    nan           |
|  25 | 100 | 100 | backtracking |  0.0067369 |  0.0058805 |  0.00343602  |  0.002768 |  0.01404  |      1.89147e+06 |
|  25 | 100 | 100 | branchBound  |  6e-06     |  5e-06     |  3.80058e-06 |  2e-06    |  1.4e-05  |    nan           |
|  25 | 100 | 100 | dynamicProg  |  0.0005364 |  0.0005305 |  2.97404e-05 |  0.000493 |  0.000605 |    nan           |
|  25 | 150 | 150 | backtracking |  0.049171  |  0.0484175 |  0.0139505   |  0.028767 |  0.072129 |      1.40428e+07 |
|  25 | 150 | 150 | branchBound  |  2.73e-05  |  1.1e-05   |  4.63371e-05 |  4e-06    |  0.000155 |    nan           |
|  25 | 150 | 150 | dynamicProg  |  0.0011287 |  0.0010585 |  0.000219374 |  0.000997 |  0.001737 |    nan           |
|  25 | 200 | 200 | backtracking |  0.135472  |  0.130679  |  0.0260298   |  0.095829 |  0.176526 |      3.97208e+07 |
|  25 | 200 | 200 | branchBound  |  2.19e-05  |  8e-06     |  3.31074e-05 |  3e-06    |  0.000103 |    nan           |
|  25 | 200 | 200 | dynamicProg  |  0.0018011 |  0.0017655 |  0.00015492  |  0.001644 |  0.002189 |    nan           |
|  30 |  50 |  50 | backtracking |  0.0002805 |  0.000227  |  0.00018902  |  0.000143 |  0.000668 |  78155.2         |
|  30 |  50 |  50 | branchBound  |  4e-06     |  3e-06     |  2.49444e-06 |  2e-06    |  9e-06    |    nan           |
|  30 |  50 |  50 | dynamicProg  |  0.0002552 |  0.000235  |  3.96002e-05 |  0.000225 |  0.000326 |    nan           |
|  30 | 100 | 100 | backtracking |  0.0279208 |  0.026862  |  0.00659902  |  0.018239 |  0.042762 |      8.43684e+06 |
|  30 | 100 | 100 | branchBound  |  1.24e-05  |  1.1e-05   |  5.64112e-06 |  6e-06    |  2.4e-05  |    nan           |
|  30 | 100 | 100 | dynamicProg  |  0.0006297 |  0.0006295 |  3.06052e-05 |  0.000586 |  0.000668 |    nan           |
|  30 | 150 | 150 | backtracking |  0.329437  |  0.293088  |  0.131859    |  0.117023 |  0.570129 |      9.94659e+07 |
|  30 | 150 | 150 | branchBound  |  7.4e-06   |  5.5e-06   |  5.46097e-06 |  2e-06    |  1.8e-05  |    nan           |
|  30 | 150 | 150 | dynamicProg  |  0.0011818 |  0.0011595 |  8.3066e-05  |  0.00108  |  0.001362 |    nan           |
|  30 | 200 | 200 | backtracking |  1.92123   |  2.03204   |  0.649435    |  1.12498  |  3.0864   |      5.6526e+08  |
|  30 | 200 | 200 | branchBound  |  1.83e-05  |  1.35e-05  |  1.68394e-05 |  4e-06    |  5.9e-05  |    nan           |
|  30 | 200 | 200 | dynamicProg  |  0.0020071 |  0.0020015 |  0.000104842 |  0.001858 |  0.002234 |    nan           |
|  35 |  50 |  50 | backtracking |  0.0007573 |  0.0006365 |  0.000715949 |  0.00025  |  0.00269  | 231773           |
|  35 |  50 |  50 | branchBound  |  4.8e-06   |  3.5e-06   |  2.82056e-06 |  2e-06    |  9e-06    |    nan           |
|  35 |  50 |  50 | dynamicProg  |  0.0002722 |  0.000261  |  2.69188e-05 |  0.000253 |  0.000345 |    nan           |
|  35 | 100 | 100 | backtracking |  0.112927  |  0.094028  |  0.0872034   |  0.021487 |  0.278132 |      3.34648e+07 |
|  35 | 100 | 100 | branchBound  |  6.2e-06   |  5e-06     |  4.04969e-06 |  2e-06    |  1.3e-05  |    nan           |
|  35 | 100 | 100 | dynamicProg  |  0.0007052 |  0.000709  |  4.04607e-05 |  0.000626 |  0.000785 |    nan           |
|  35 | 150 | 150 | backtracking |  2.98914   |  2.34364   |  1.99051     |  1.05542  |  7.56235  |      8.50774e+08 |
|  35 | 150 | 150 | branchBound  |  3.46e-05  |  9.5e-06   |  4.54977e-05 |  4e-06    |  0.000133 |    nan           |
|  35 | 150 | 150 | dynamicProg  |  0.0013979 |  0.0013625 |  0.000114408 |  0.001294 |  0.001695 |    nan           |
|  35 | 200 | 200 | backtracking | 25.6409    | 24.2257    |  9.62212     | 14.5455   | 42.4237   |      8.2102e+09  |
|  35 | 200 | 200 | branchBound  |  6.65e-05  |  2.45e-05  |  0.000101014 |  6e-06    |  0.000276 |    nan           |
|  35 | 200 | 200 | dynamicProg  |  0.0023878 |  0.002339  |  0.000104643 |  0.002298 |  0.002569 |    nan           |
|  40 |  50 |  50 | backtracking |  0.0022582 |  0.0017115 |  0.00155572  |  0.00058  |  0.005433 | 705336           |
|  40 |  50 |  50 | branchBound  |  4.3e-06   |  4e-06     |  2.58414e-06 |  1e-06    |  9e-06    |    nan           |
|  40 |  50 |  50 | dynamicProg  |  0.0003178 |  0.0003025 |  5.04861e-05 |  0.000292 |  0.00046  |    nan           |
|  40 | 100 | 100 | backtracking |  0.275236  |  0.249626  |  0.161412    |  0.100883 |  0.644119 |      8.78447e+07 |
|  40 | 100 | 100 | branchBound  |  1.08e-05  |  1e-05     |  6.3561e-06  |  2e-06    |  2e-05    |    nan           |
|  40 | 100 | 100 | dynamicProg  |  0.0007886 |  0.0007735 |  5.9388e-05  |  0.000747 |  0.000949 |    nan           |
|  40 | 150 | 150 | backtracking | 10.909     |  6.25301   | 11.0507      |  2.12006  | 36.2309   |      3.67144e+09 |
|  40 | 150 | 150 | branchBound  |  0.0002407 |  1.5e-05   |  0.000648726 |  3e-06    |  0.002081 |    nan           |
|  40 | 150 | 150 | dynamicProg  |  0.0017311 |  0.001458  |  0.000749558 |  0.001363 |  0.003842 |    nan           |

## Testes Estatísticos

Foi utilizado o teste de Friedman para comparar os três algoritmos em cada combinação (n,W,V).

|   n |   W |   V |   samples |   statistic |      pvalue | significant   |
|----:|----:|----:|----------:|------------:|------------:|:--------------|
|  10 |  50 |  50 |        10 |        20   | 4.53999e-05 | Sim           |
|  10 | 100 | 100 |        10 |        20   | 4.53999e-05 | Sim           |
|  10 | 150 | 150 |        10 |        20   | 4.53999e-05 | Sim           |
|  10 | 200 | 200 |        10 |        20   | 4.53999e-05 | Sim           |
|  15 |  50 |  50 |        10 |        20   | 4.53999e-05 | Sim           |
|  15 | 100 | 100 |        10 |        20   | 4.53999e-05 | Sim           |
|  15 | 150 | 150 |        10 |        20   | 4.53999e-05 | Sim           |
|  15 | 200 | 200 |        10 |        20   | 4.53999e-05 | Sim           |
|  20 |  50 |  50 |        10 |        20   | 4.53999e-05 | Sim           |
|  20 | 100 | 100 |        10 |        18.2 | 0.000111666 | Sim           |
|  20 | 150 | 150 |        10 |        20   | 4.53999e-05 | Sim           |
|  20 | 200 | 200 |        10 |        20   | 4.53999e-05 | Sim           |
|  25 |  50 |  50 |        10 |        16.8 | 0.000224867 | Sim           |
|  25 | 100 | 100 |        10 |        20   | 4.53999e-05 | Sim           |
|  25 | 150 | 150 |        10 |        20   | 4.53999e-05 | Sim           |
|  25 | 200 | 200 |        10 |        20   | 4.53999e-05 | Sim           |
|  30 |  50 |  50 |        10 |        15.2 | 0.000500451 | Sim           |
|  30 | 100 | 100 |        10 |        20   | 4.53999e-05 | Sim           |
|  30 | 150 | 150 |        10 |        20   | 4.53999e-05 | Sim           |
|  30 | 200 | 200 |        10 |        20   | 4.53999e-05 | Sim           |
|  35 |  50 |  50 |        10 |        16.8 | 0.000224867 | Sim           |
|  35 | 100 | 100 |        10 |        20   | 4.53999e-05 | Sim           |
|  35 | 200 | 200 |        10 |        20   | 4.53999e-05 | Sim           |
|  40 |  50 |  50 |        10 |        20   | 4.53999e-05 | Sim           |
|  40 | 100 | 100 |        10 |        20   | 4.53999e-05 | Sim           |
|  40 | 150 | 150 |        10 |        18.2 | 0.000111666 | Sim           |

## Interpretação

Foram realizados 26 testes estatísticos.

26 apresentaram diferença estatisticamente significativa.

0 apresentaram empate estatístico.

## Gráficos

### W=50  V=50

Tempo de execução:

![Tempo](graphs/time_W50_V50.png)

Nós visitados:

![Nós](graphs/nodes_W50_V50.png)

### W=100  V=100

Tempo de execução:

![Tempo](graphs/time_W100_V100.png)

Nós visitados:

![Nós](graphs/nodes_W100_V100.png)

### W=150  V=150

Tempo de execução:

![Tempo](graphs/time_W150_V150.png)

Nós visitados:

![Nós](graphs/nodes_W150_V150.png)

### W=200  V=200

Tempo de execução:

![Tempo](graphs/time_W200_V200.png)

Nós visitados:

![Nós](graphs/nodes_W200_V200.png)

## Conclusões

Tempo médio dos algoritmos:

- **branchBound** : 0.000019 segundos
- **dynamicProg** : 0.000838 segundos
- **backtracking** : 1.565582 segundos

Em média, o algoritmo mais rápido foi **branchBound**.

Observa-se que o Backtracking possui crescimento exponencial do tempo de execução, enquanto o Branch and Bound reduz significativamente o espaço de busca através das podas. A Programação Dinâmica apresenta comportamento dependente das capacidades da mochila, sendo pouco sensível ao número de itens quando comparada aos demais métodos.
