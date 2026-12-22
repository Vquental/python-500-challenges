"""
Exercício 021 - Calcule o salário líquido subtraindo três descontos informados.

Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
 Calcule o salário líquido subtraindo três descontos informados.

"""
IVA = 0.14
IRT = 0.16
IAC  = 0.05

total_imposto = (IVA + IRT + IAC)

salarioAtual = float(input("Salário Bruto: "))
total_imposto *= salarioAtual 
salarioAtual -= total_imposto 

print(f"Total de imposto: {total_imposto: .2f} kzs")
print(f"Salario: {salarioAtual: .2f} kzs")