"""
Exercício 019 - Calcule a velocidade média a partir da distância e do tempo
Nível: 01 - Fundamentos
Tema: Unidades e conversões

Linguagem: Python

Problema:
  Calcule a velocidade média a partir da distância e do tempo
"""
try:
    distancia = float(input("Distância (km): "))
    tempo = float(input("Tempo (s): "))
    
    tempo = tempo / 3600
    velocidade_media = distancia / tempo

except ZeroDivisionError:
    print("Divisão por Zero: ")    
except ValueError:
    "Erro: Apenas números"  
else:
    print(f"Velocidade média: {velocidade_media: .2f} km/h")

