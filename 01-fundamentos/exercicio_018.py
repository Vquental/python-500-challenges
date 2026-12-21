"""
Exercício 018 -  Calcule o consumo médio de combustível em km/l.
Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
  Calcule o consumo médio de combustível em km/l.
"""
try:

    KilometroAndado = float(input("Quantos quilómetros: "))
    consumo = float(input("Quantos Litros combustível gastou: "))
    combustivelGasto = KilometroAndado / consumo

except ZeroDivisionError:
    print("Erro: Divisão por Zero")
except ValueError:
    print("Erro: Apenas números")    
    
print(f"Consumiu: {combustivelGasto: .2f} km/l ") 