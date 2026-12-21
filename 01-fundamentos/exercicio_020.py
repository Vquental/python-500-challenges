"""
Exercício 020 - Calcule o preço final após acrescentar uma taxa percentual
Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
 Calcule o preço final após acrescentar uma taxa percentual
"""
TAXA_IMPOSTO = 0.14
valorProduto = float(input("Preço do Produto: ")) 

imposto = valorProduto * TAXA_IMPOSTO
precoFinal = valorProduto + imposto

print(f"Preço final: {precoFinal: .2f} kzs")

