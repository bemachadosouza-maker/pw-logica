from decimal import Decimal

horas = Decimal(input("Horas trabalhadas por semana: ").replace(",","."))
valor = Decimal(input("Valor por hora (R$): ").replace(",","."))

salario_semanal = horas * valor
salario_mensal = salario_semanal * 4

print(f"Salario semanal: R$ {salario_semanal:.2f}".replace(",","."))
print(f"Salario mensal: R$ {salario_mensal:2f}".replace(",","."))