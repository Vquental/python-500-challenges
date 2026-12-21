"""
Exercício 017 - Converta uma quantia em kwanzas para cêntimos, usando uma unidade mínima definida por ti.
Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
 Converta uma quantia em kwanzas para cêntimos, usando uma unidade mínima definida por ti.
"""
CENTIMO_POR_KWANZA = 100

quantia = float(input("Informe a quantia em kwanzas: "))

valorConvertido = int(quantia * CENTIMO_POR_KWANZA)

print(f"Equivale: {valorConvertido} Cêntimos ")