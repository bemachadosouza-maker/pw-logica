def situacao(nota):
    if nota >= 7:
        return "Aprovado"
    elif nota >= 5:
        return "Recuperação"
    else:
        return "Reprovado"

nome = input("Qual seu nome? ")
nota = float(input("Qual sua Nota: "))
print(f"O nome é: {nome} e a nota foi {nota}")
print(situacao{nota})