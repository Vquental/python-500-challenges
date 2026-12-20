"""
Exercício 016 - Converta segundos em horas, minutos e segundos.
Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
 Converta segundos em horas, minutos e segundos.
"""

segundo = int(input("Quantos segundos: "))

hora = segundo // 3600 
resto = segundo % 3600

minuto = resto // 60
segundo_final = resto % 60

print(f"{hora} horas : {minuto} minutos : {segundo_final} segundos")