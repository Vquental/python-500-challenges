"""
Exercício 012 -  Converta metros em centímetros e milímetros
Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
 Converta metros em centímetros e milímetros

"""
metro = float(input("Quantos metros : "))

centimetro = metro * 100
melimetro = centimetro * 10
print(f"Quilómetro: {centimetro: .1f}cm, Milimetro: {melimetro: .1f}mm")