# Relatório de Avaliação Experimental - Problema da Mochila 0-1 (Dual-Capacity)

Este relatório apresenta a análise empírica dos três algoritmos implementados: Backtracking, Branch and Bound, e Programação Dinâmica.

## 1. Metodologia
Foram utilizadas as 10 instâncias de exemplo fornecidas, variando de 2 a 9 itens, com capacidades de peso até 200 e volume até 200. Os tempos foram coletados em ambiente Linux utilizando o sistema de benchmark automatizado.

## 2. Resultados e Análise Visual
### 2.1 Crescimento em função de N
![Crescimento vs N](scripts/plot_n.png)

Como observado no gráfico acima, para os valores pequenos de N dos exemplos, a **Programação Dinâmica** apresenta o maior tempo de execução absoluto. Isso ocorre porque a DP aloca e preenche uma tabela proporcional a $W \times V$ (até $200 \times 200 = 40.000$ células), independentemente de N ser pequeno. Já o **Branch and Bound** e o **Backtracking** são extremamente eficientes para N reduzido, pois o espaço de busca explorado é mínimo.

### 2.2 Crescimento em função da Capacidade
![Crescimento vs Capacidade](scripts/plot_cap.png)

Este gráfico reforça que o tempo da DP está fortemente atrelado às capacidades da mochila. Enquanto as curvas de Backtracking/B&B permanecem baixas, a curva da DP sobe linearmente com o aumento de $W$ e $V$.

## 3. Testes Estatísticos
- **Teste**: Friedman Chisquare (comparação pareada de métodos entre instâncias).
- **Estatística**: 16.8000
- **P-Valor**: 2.2487e-04

> [!IMPORTANT]
> **Resultado**: Houve diferença estatisticamente significativa entre os métodos (p < 0.05). Isso indica que o desempenho dos algoritmos não é equivalente nestas instâncias.

## 4. Descobertas e Conclusões
- **Dominância em Pequena Escala**: Para $n < 10$, o Branch and Bound é o vencedor absoluto. O custo de inicialização da DP não compensa a busca reduzida do B&B.
- **Sensibilidade da DP**: A Programação Dinâmica é 'sensível às dimensões' ($W, V$), enquanto o Backtracking é 'sensível à quantidade' ($n$).
- **Sustentabilidade do B&B**: O Branch and Bound se provou consistentemente melhor ou igual ao Backtracking puro, graças à poda por relaxação fracionária que evita ramos inúteis.
