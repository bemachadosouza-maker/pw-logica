def aumento(sal1):
    return sal1 * 0.15



sal1 = float(input("Qual seu salário R$: "))

print(f"Seu novo salário com 15% de aumento é R$ {aumento(sal1) + (sal1):.2f}")