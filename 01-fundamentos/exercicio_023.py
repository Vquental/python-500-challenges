"""
Calcule o IMC a partir do peso e altura, apresentando apenas o valor numérico.


Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
Calcule o IMC a partir do peso e altura, apresentando apenas o valor numérico.
IMC = Peso ÷ (Altura × Altura)
"""

peso = float(input("Peso (kg): "))
altura = float(input("Altura (m): "))

IMC = peso / (altura * altura)

print(f"IMC: {IMC: .2f} ")