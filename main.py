'''
Numeros Randomicos
- no fundo sao pseudoaleatorios
'''

import random

NumeroQualquer = 5 # quero 5 numeros diferentes

#metodos diferentes para obter os mesmos resultados
print(random.sample(range(1, NumeroQualquer + 1 ), NumeroQualquer)) # nums int

print([random.randint(1, 100)for _ in range(6)]) # nums int de outra forma, um looping

print([round(random.uniform(1, 10),3) for _ in range(5)]) # nums decimais (muitas casas) --> podemos arredondar resultado

'''
# num aleatorios viciados - fixando a semente geradora (controlando a aleatoriedade
random.seed(2) # funcao fixa gerador de nums aleatorios, conseguindo garantir que sempre sejam levados os mesmos nums que rodamos
print([random.randint(1, 100) for _ in range(9)])
'''

Amostra = ["Gabriel", "Gustavo", "Lucas", "Camila", "João", "Gabriela"]
print(random.sample(Amostra, 3))

# Gerar Sorteios com Nomes Pseudoaleatórios Viciados:
import numpy as np

Amostra = ["Gabriel", "Gustavo", "Lucas", "Camila", "João", "Gabriela"]
vies = [0.1, 0.2, 0.05, 0.15, 0.1, 0.4] # Gabriel 10% de aparecer, Gustavo 20%, Lucas 5% ...
print(np.random.choice(Amostra, size=3, replace=False, p=vies)) # probabilidade de cada elemento é o vies colocado la em cima
# Gabriela maior probabilidade de ganhar do que o Lucas
# soma de todas as probabilidades tem que dar 1 