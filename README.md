## Alunos
- Eric Gabriel Caetano
- Felipe da Silva Chawischi
- Gabriel Felipe Alves Bandoch
- João Guilherme Tamanini Dalmarco

# Jogo da Velha — Explicação das Abordagens

---

## Opção 1 — Busca Heurística

### Heurística utilizada

O computador toma decisões seguindo uma sequência fixa de prioridades:

1. **Vencer se possível:** testa cada posição livre; se colocar "O" ali resultar em vitória, joga nessa posição imediatamente.
2. **Bloquear a vitória do adversário:** testa cada posição livre; se colocar "X" ali completaria uma linha do humano, bloqueia essa posição.
3. **Escolher o centro:** a posição central (índice 4) participa de 4 linhas vencedoras, sendo estrategicamente a mais valiosa.
4. **Escolher um canto:** cantos (índices 0, 2, 6, 8) participam de 3 linhas cada, sendo as segundas melhores posições.
5. **Escolher qualquer posição livre:** fallback aleatório quando nenhuma das regras anteriores se aplica.

Essa heurística é **gulosa** (greedy): aplica sempre a melhor regra disponível no momento, sem calcular consequências futuras. É simples, eficiente e suficiente para um jogo determinístico de escopo pequeno como o jogo da velha.

---

## Opção 2 — Quadrado Mágico Lo Shu

### O que é o Quadrado Mágico Lo Shu

O Lo Shu é uma grade 3×3 com os números de 1 a 9, onde toda linha, coluna e diagonal soma **15**:

```
2 | 7 | 6      soma de cada linha:    2+7+6 = 15
---------                             9+5+1 = 15
9 | 5 | 1                             4+3+8 = 15
---------      soma de cada coluna:   2+9+4 = 15
4 | 3 | 8                             7+5+3 = 15
                                      6+1+8 = 15
               diagonais:             2+5+8 = 15
                                      6+5+4 = 15
```

### Como foi aplicado no programa

Cada posição do tabuleiro recebe o valor Lo Shu correspondente. Um jogador **vence** quando ocupa três posições cuja soma Lo Shu é 15 — exatamente uma das 8 linhas vencedoras do tabuleiro.

Com isso, é possível:

- **Detectar vitória iminente:** se o PC já ocupa 2 posições de uma linha e a soma de seus valores Lo Shu mais o valor da terceira posição (livre) é igual a 15, então jogar lá resulta em vitória.
- **Detectar bloqueio necessário:** a mesma lógica, aplicada para as peças do humano.
- **Avaliar potencial estratégico:** posições que participam de mais linhas abertas têm pontuação maior, com o valor Lo Shu como critério de desempate.

A detecção de ameaça pode ser feita sem verificar todas as combinações — basta calcular `15 - soma_das_duas_posições_ocupadas` para obter o valor Lo Shu da posição que completaria a linha.

---

## Comparação entre as abordagens

| Aspecto | Heurística | Lo Shu |
|---|---|---|
| Complexidade de implementação | Baixa | Média |
| Lógica central | Regras explícitas em ordem de prioridade | Propriedade matemática da soma = 15 |
| Detectar ameaça/vitória | Simular jogada e verificar | Calcular soma Lo Shu dos valores ocupados |
| Facilidade de compreensão | Intuitiva e direta | Requer entender o quadrado mágico |
| Extensibilidade | Fácil adicionar novas regras | A estrutura matemática é fixa |
| Diferença prática de resultado | Equivalentes para jogo da velha (sem erros, terminam em empate contra jogador ótimo) | |

A heurística é mais fácil de implementar porque as regras são descritas em português simples e traduzidas diretamente em código. O Lo Shu exige primeiro compreender a representação matemática e depois mapear as condições do jogo para somas numéricas — mais elegante matematicamente, porém com uma curva de entendimento inicial maior.
