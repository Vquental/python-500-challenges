
"""
Exercício 001 - Apresentação pessoal

Nível: 01 - Fundamentos
Tema: Saída de dados
Linguagem: Python

Problema:
Escreva um programa que apresente o seu nome,
idade e objectivo nesta jornada de aprendizagem.

Entrada:
Não necessita de entrada do utilizador.

Saída:
Nome, idade e objectivo.
"""

try:
    num1 = float(input("Primeiro Número: "))
    num2 = float(input("Segundo Número: "))

    div = num1 / num2
    print(f"Resultado: {div}")
    
except ZeroDivisionError:
    print("Erro Divisão por Zero")
    
