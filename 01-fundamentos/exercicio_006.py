
"""
Exercício 006 - Converta uma temperatura de Celsius para Fahrenheit.

Nível: 01 - Fundamentos
Tema: conversão
Linguagem: Python

Problema:
Escreva um programa que converta uma temperatura de Celsius para Fahrenheit. F = (°C × 9/5) + 32.

"""
print("Conversor de temperatura Celsius para Fahrenheit")
temperatura = float(input("Informe a temperatura em Celsius: "))

fahrenheit = (temperatura * 9/5) + 32
print(f"Temperatura em Fahrenheit: {fahrenheit:.1f}ºf")


