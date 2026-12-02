print("=== CONVERSOR DE TEMPERATURA ===")

celsius = float(input("Temperatura em celsius: "))
fahrenheit = float(input("Temperatura em fahrenheit: "))
fahrenheit = (celsius * 9/5) + 32
print(f"{celsius}°C = {fahrenheit:.1f} °F")
Celsius = (celsius * 1.8) + 32
print(f"{fahrenheit}F° = {Celsius}°C")