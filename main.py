notas = {
    "ana": 8.5,
    "Bruno": 6.0,
    "Caria": 9.2,
}

print(f"Nota da Ana: {notas['ana']}")

for nome, nota in notas.items():
    print(f"{nome} tirou {nota}")