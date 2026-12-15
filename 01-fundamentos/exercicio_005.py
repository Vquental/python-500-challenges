
"""
Exercício 005 - converter quantidade de horas em minutos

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
print("---Conversor de Horas ---")

minuto = int(input("Informe uma quantidade de minutos: "))

hora = minuto // 60
minuto = minuto % 60

print(f"Conversão: {hora}h : {minuto}min")


