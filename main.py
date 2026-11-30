dia = int(input("Digite um número de: (1- 7)"))

match dia:
    case 1:
        print("Domingo")
    case 2:
        print("segunda-feira")
    case 3:
        print("Terça-feira")
    case 4:
        print("Quarta-feira")
    case 5:
        print("Quinta-feira")
    case 6:
        print("Sexta-feira")
    case 7:
        print("Sabado")
    case _:
        print("Dia invalido")