tabuleiro = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]

def mostrar(tabuleiro):
    print()
    for i, linha in enumerate(tabuleiro):
        print(f"{linha[0]} | {linha[1]} | {linha[2]}")
        if i < 2:
            print("---+---+---")
    print()

def jogar(tabuleiro, linha, coluna, símbolo):
    if tabuleiro[linha][coluna] != " ":
        return False
    tabuleiro[linha][coluna] = símbolo
    return True

def venceu(tabuleiro, simbolo):
    for i in range(3):
        if all(tabuleiro[i][j] == simbolo for j in range(3)):
            return True
        if all(tabuleiro[j][i] == simbolo for j in range(3)):
            return True

    if all(tabuleiro[i][i] == simbolo for i in range(3)):
        return True

    if all(tabuleiro[i][2 - i] == simbolo for i in range(3)):
        return True

    return False

while True:
    tabuleiro = [[" ", " ", " "], [" ", " ", " "], [" ", " ", " "]]
    jogador = "X"
    jogadas = 0

    while True:
        mostrar(tabuleiro)
        print(f"Vez do jogador {jogador}")

        try:
            linha = int(input("Linha (0 - 2): "))
            coluna = int(input("Coluna (0 - 2): "))
        except ValueError:
            print("Digite apenas números!")
            continue

        if linha not in range(3) or coluna not in range(3):
            print("Linha ou coluna inválida! Tente de novo.")
            continue

        if not jogar(tabuleiro, linha, coluna, jogador):
            print("Casa ocupada! Tente de novo.")
            continue

        jogadas += 1

        if venceu(tabuleiro, jogador):
            mostrar(tabuleiro)
            print(f"Jogador {jogador} venceu!")
            break

        if jogadas == 9:
            mostrar(tabuleiro)
            print("Empate!")
            break

        jogador = "O" if jogador == "X" else "X"

    novamente = input("Jogar novamente? (s/n): ").lower()

    if novamente != "s":
        break