"""
Jogo da Velha — Opção 1: Busca Heurística
==========================================
Heurística utilizada (ordem de prioridade):
  1. Vencer se possível (completar 3 em linha)
  2. Bloquear vitória do adversário
  3. Escolher o centro (posição 4)
  4. Escolher um canto disponível (0, 2, 6, 8)
  5. Escolher qualquer posição livre

O humano joga com 'X', o computador com 'O'.
"""

import random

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

def jogada_heuristica(tabuleiro):
    # 1. Vencer se possível
    for i in range(9):
        if tabuleiro[i] is None:
            tabuleiro[i] = "O"
            if verificar_vencedor(tabuleiro, "O"):
                tabuleiro[i] = None
                print("  [PC] Jogada vencedora!")
                return i
            tabuleiro[i] = None

    # 2. Bloquear vitória do adversário
    for i in range(9):
        if tabuleiro[i] is None:
            tabuleiro[i] = "X"
            if verificar_vencedor(tabuleiro, "X"):
                tabuleiro[i] = None
                print("  [PC] Bloqueando sua vitória.")
                return i
            tabuleiro[i] = None

    # 3. Escolher o centro
    if tabuleiro[4] is None:
        print("  [PC] Escolheu o centro.")
        return 4

    # 4. Escolher um canto
    cantos = [c for c in [0, 2, 6, 8] if tabuleiro[c] is None]
    if cantos:
        escolha = random.choice(cantos)
        print("  [PC] Escolheu um canto.")
        return escolha

    # 5. Qualquer posição livre
    livres = [i for i in range(9) if tabuleiro[i] is None]
    escolha = random.choice(livres)
    print("  [PC] Jogou em posição livre.")
    return escolha

def jogar():
    tabuleiro = [None] * 9
    turno = "humano"

    print("=== Jogo da Velha — Heurística ===")
    print("Posições do tabuleiro:")
    print("  0 | 1 | 2")
    print("  ---------")
    print("  3 | 4 | 5")
    print("  ---------")
    print("  6 | 7 | 8")
    print()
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
            print("Vez do computador...")
            pos = jogada_heuristica(tabuleiro)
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