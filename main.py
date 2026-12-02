def dobro(numero):
    return numero * 2

def triplo(numero):
    return numero * 3

def metade(numero):
    return numero / 2

numero = float(input("Digite um número: "))

print("Esse e o dobro do numero", {dobro(numero)})
print("Essa é o triplo do número", {triplo(numero)})
print("Esse é a metade do número", {metade(numero)})