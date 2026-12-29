"""
Calcule o troco depois de uma compra.

Nível: 01 - Fundamentos
Tema:  Expressões e fórmulas

Linguagem: Python

Problema:
 Erro de identação: o ultimo printf estava fora do bloco else que permitia que mesmo havendo erro o resultado ainda era exibido.
 Apôs isso verifiquei que havia mais um erro  com operador relacional no if estava usando o menor no lugar do maior ex.: "Se o total da compra fosse menor que o valor entregue, dá erro".
 Por exemplo, se a compra custar 500 Kzs e o cliente entregar 1000 Kzs, o programa dizia que o valor é insuficiente! 
 """
total_compra = float(input("Total da Compra (kzs): "))
valor_entregue = float(input("Valor entregue (kzs): "))
if total_compra > valor_entregue:
    print("Erro: Valor insuficiente")
else:    
    troco = valor_entregue - total_compra
    print(f"Seu troco: {troco: .2f}")