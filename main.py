num1 = float(input("Primeiro número: "))
operacao = input("operação (+, -, *, /): ")
num2 = float(input("Segundo número: "))

match operacao:
    case "+":
        print(f"Resultado: {num1 + num2}")
    case "-":
        print(f"Resultado: {num1 - num2}")
    case "*":
        print(f"Resultado: {num1 * num2}")

    case "/":
        if num2 != 0:
            print(f"Resultado: {num1 / num2}")
        else: print("Erro, Divisão por zero!")
    case _:
        print("Operação Invalida!")