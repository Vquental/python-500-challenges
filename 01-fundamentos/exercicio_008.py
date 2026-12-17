
"""
Exercício 008- Calcule o perímetro de um quadrado.

Nível: 01 - Fundamentos
Tema: conversão
Linguagem: Python

Problema:
Calcule o perímetro de um quadrado.

"""

print("Digite o valor dos 4 lados do quadrado:")
count = 0
soma = 0

while count < 4 and count >= 0:
    print(f"Lado: {count+1} ")
    quadrado = float(input())
    soma += quadrado   
    count+=1

print(f"Perimetro do quadrado: {soma}") 