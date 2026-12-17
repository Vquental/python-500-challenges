
"""
Exercício 007 - Calcule a área de um retângulo a partir da largura e altura.

Nível: 01 - Fundamentos
Tema: conversão
Linguagem: Python

Problema:
Calcule a área de um retângulo a partir da largura e altura A = b × h

"""

largura = float(input("Informe o valor da largura em metros: "))
altura  = float(input("Informe o valor da Altura em metros: "))

area = largura * altura

print(f"Resultado: {area:2.f}m²")