
"""
Exercício 009- Calcule a área e o perímetro de um círculo, dado o raio.
Nível: 01 - Fundamentos
Tema: Cálculos do quotidiano

Linguagem: Python

Problema:
Calcule a área e o perímetro de um círculo, dado o raio.

"""
raio = float(input("Informe o valor do Raio: "))

largura = float(input("Informe o valor da largura em metros: "))
altura  = float(input("Informe o valor da Altura em metros: "))

area = largura * altura
p = 2 * 3.14 * raio

print(f"area: {area:.2f}m² perímetro de um círculo: {p:.2f}m")