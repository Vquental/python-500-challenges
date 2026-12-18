"""
Exercício 010 - Leia três notas e calcule a média aritmética.
Nível: 01 - Fundamentos
Tema: Cálculos do quotidiano

Linguagem: Python

Problema:
Leia três notas e calcule a média aritmética.

"""

notas1 = float(input("Escreva a primeira nota: "))
notas2 = float(input("Escreva a segunda nota: "))
notas3 = float(input("Escreva a terceira nota: "))

media = (notas1 + notas2 + notas3) / 3

if media < 9.0:
    print("Reprovado")
else:        
    print("Aprovado")

print(f"Média final: {media:.2f} ")