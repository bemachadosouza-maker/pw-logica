import random

senha = random.randint(1,20)
tentativas = 0

print("Pensei num número de 1 a 20, tente adivinhar!")

while True:
    palpite = int(input("\nSeu palpite: "))
    tentativas += 1

    if palpite == sehna:
        print(F"Acertou em {tentativas} Tentativas!")
        break
    elif palpite < senha:
        print("Muito baixo! Tenta um número maior!")
    else:
        print("Muito alto! Tente um número menor!")
    
if tentativas <= 3:
    print("Excelnte, Você e muito bom")
elif tentativas <= 6:
    print("Nada mal!")
else:
    print("Foi dificil hein!")