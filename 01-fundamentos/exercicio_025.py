"""
 Exercicio 025 - Calcule a média ponderada de três avaliações e respetivos pesos.

Nível: 01 - Fundamentos
Tema:  Expressões e fórmulas

Linguagem: Python

Problema:
  Apartir deste exercicício comecei a prestar mais atenção aos detalhes e implementar conceitos aprendidos anteriormente de outros exercicios
  como ciclos, exeption e a lógica de resolução em si, no princípio estava mais focado em terminar logo os 500 exercicios, mais agora decidi
  aprender a fundo e desenvolver o meu pensamento programador. Hoje aprendi que no python nos podemos usar um operador de encadeamento para não
  repetir a variavel e deixar o codigo mais limpo.
 """
av1 = float(input("Resultado da 1º prova parcelar: "))
av2= float(input("Resultado da 2º prova parcelar: "))
av3 = float(input("Resultado da 3º exame: "))

p1 = 0.2
p2 = 0.2
p3 = 0.6

soma_peso = p1 + p2 + p3
## antes havia feito: if (av1 < 0 or av1 > 20 ) or (av2 < 0 or av2 > 20) or (av3 < 0 or av3 > 20):
if not (0 <= av1 <= 20 ) or not (0 <= av2 <= 20 ) or  not (0 <= av3 <= 20 ): 
    print("Erro: As notas devem estar entre 0 e 20.")
else:
    media = ((av1 * p1) + (av2 * p2) + (av3 * p3) ) / soma_peso
    print(f"Media: {media: .2f}")

