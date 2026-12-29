"""
Exercício 022 - Calcule o montante final de uma compra com preço, quantidade e desconto.


Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
Calcule o montante final de uma compra com preço, quantidade e desconto.

"""
preco = float(input("Preço da compra: "))
quantidade = int(input("Quantidade Produto: "))
desconto = float(input("Desconto (%): "))

subtotal = (preco * quantidade)
montante_final =  subtotal - (subtotal * desconto / 100)

print(f"Montante Final: {montante_final:.2f} kzs")