"""
Jogo da Velha — Opção 2: Quadrado Mágico Lo Shu
=================================================
O Quadrado Mágico Lo Shu é uma grade 3x3 onde cada número de 1 a 9
aparece exatamente uma vez e toda linha, coluna e diagonal soma 15:

    2 | 7 | 6
    ---------
    9 | 5 | 1
    ---------
    4 | 3 | 8

Mapeamento para o tabuleiro do jogo:
  posição 0 → valor 2   posição 1 → valor 7   posição 2 → valor 6
  posição 3 → valor 9   posição 4 → valor 5   posição 5 → valor 1
  posição 6 → valor 4   posição 7 → valor 3   posição 8 → valor 8

Estratégia Lo Shu:
  - Um jogador vence quando seus três valores em uma linha somam 15.
  - Para detectar vitória iminente: se um jogador já ocupa 2 posições
    em uma linha/coluna/diagonal e a terceira está livre, a soma dos
    dois valores Lo Shu presentes + o valor da posição livre = 15.
  - O PC usa essa lógica para: (1) completar vitória, (2) bloquear o
    adversário, (3) escolher a posição com maior potencial estratégico.

O humano joga com 'X', o computador com 'O'.
"""

LO_SHU = [2, 7, 6, 9, 5, 1, 4, 3, 8]

LINHAS_VENCEDORAS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8],  # linhas
    [0, 3, 6], [1, 4, 7], [2, 5, 8],  # colunas
    [0, 4, 8], [2, 4, 6],             # diagonais
]

def exibir_tabuleiro(tabuleiro):
    simbolos = {None: ".", "X": "X", "O": "O"}
    print()
    for i in range(0, 9, 3):
        linha = " | ".join(simbolos[tabuleiro[j]] for j in range(i, i + 3))
        print(f"  {linha}")
        if i < 6:
            print("  ---------")
    print()

def verificar_vencedor(tabuleiro, jogador):
    return any(all(tabuleiro[i] == jogador for i in linha)
               for linha in LINHAS_VENCEDORAS)

def empate(tabuleiro):
    return all(c is not None for c in tabuleiro)

def melhor_posicao_lo_shu(tabuleiro, atacante, defensor):
    """
    Verifica se 'atacante' tem 2 posições em alguma linha com a
    terceira livre. Retorna o índice da posição livre, ou None.
    Usa a propriedade Lo Shu: soma dos 3 valores na linha = 15.
    """
    for linha in LINHAS_VENCEDORAS:
        do_atacante = [i for i in linha if tabuleiro[i] == atacante]
        livres = [i for i in linha if tabuleiro[i] is None]

        if len(do_atacante) == 2 and len(livres) == 1:
            soma_lo = sum(LO_SHU[i] for i in do_atacante)
            posicao_livre = livres[0]
            # Confirma pela soma Lo Shu: soma dos 2 + valor da livre = 15
            if soma_lo + LO_SHU[posicao_livre] == 15:
                return posicao_livre
    return None

def jogada_lo_shu(tabuleiro):
    # 1. Vencer: completar linha própria
    pos = melhor_posicao_lo_shu(tabuleiro, "O", "X")
    if pos is not None:
        soma = sum(LO_SHU[i] for i in next(
            l for l in LINHAS_VENCEDORAS if pos in l and
            sum(1 for j in l if tabuleiro[j] == "O") == 2
        ))
        print(f"  [PC] Soma Lo Shu: {soma} + {LO_SHU[pos]} = 15 → vitória!")
        return pos

    # 2. Bloquear: impedir linha do adversário
    pos = melhor_posicao_lo_shu(tabuleiro, "X", "O")
    if pos is not None:
        print(f"  [PC] Bloqueio Lo Shu na posição {pos} (valor {LO_SHU[pos]}).")
        return pos

    # 3. Posição com maior potencial estratégico
    # Escolhe a posição livre que participa do maior número de
    # linhas ainda abertas (sem peças do adversário), ponderada
    # pelo valor Lo Shu para desempate.
    melhor_score = -1
    melhor_pos = -1
    for i in range(9):
        if tabuleiro[i] is not None:
            continue
        score = 0
        for linha in LINHAS_VENCEDORAS:
            if i not in linha:
                continue
            tem_adversario = any(tabuleiro[j] == "X" for j in linha)
            if not tem_adversario:
                proprias = sum(1 for j in linha if tabuleiro[j] == "O")
                score += proprias + 1
        # Valor Lo Shu como critério de desempate
        score_final = score * 10 + LO_SHU[i]
        if score_final > melhor_score:
            melhor_score = score_final
            melhor_pos = i

    print(f"  [PC] Posição Lo Shu {LO_SHU[melhor_pos]} com melhor potencial.")
    return melhor_pos

def jogar():
    tabuleiro = [None] * 9
    turno = "humano"

    print("=== Jogo da Velha — Quadrado Mágico Lo Shu ===")
    print()
    print("Valores Lo Shu de cada posição:")
    for i in range(0, 9, 3):
        print(f"  {LO_SHU[i]} | {LO_SHU[i+1]} | {LO_SHU[i+2]}")
        if i < 6:
            print("  ---------")
    print()
    print("Toda linha, coluna e diagonal soma 15.")
    print("Você é X. Boa sorte!")

    while True:
        exibir_tabuleiro(tabuleiro)

        if turno == "humano":
            while True:
                try:
                    pos = int(input("Sua jogada (0-8): "))
                    if 0 <= pos <= 8 and tabuleiro[pos] is None:
                        break
                    print("  Posição inválida ou ocupada. Tente novamente.")
                except ValueError:
                    print("  Digite um número de 0 a 8.")
            tabuleiro[pos] = "X"
        else:
            print("Vez do computador (Lo Shu)...")
            pos = jogada_lo_shu(tabuleiro)
            tabuleiro[pos] = "O"

        if verificar_vencedor(tabuleiro, "X"):
            exibir_tabuleiro(tabuleiro)
            print("Você venceu! Parabéns!")
            break
        if verificar_vencedor(tabuleiro, "O"):
            exibir_tabuleiro(tabuleiro)
            print("O computador venceu!")
            break
        if empate(tabuleiro):
            exibir_tabuleiro(tabuleiro)
            print("Empate!")
            break

        turno = "pc" if turno == "humano" else "humano"

    jogar_novamente = input("\nJogar novamente? (s/n): ").strip().lower()
    if jogar_novamente == "s":
        jogar()

if __name__ == "__main__":
    jogar()