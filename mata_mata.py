import random

# Lista com 16 times
times = [
    "Flamengo", "Palmeiras", "Corinthians", "São Paulo",
    "Grêmio", "Internacional", "Cruzeiro", "Atlético-MG",
    "Santos", "Vasco", "Botafogo", "Fluminense",
    "Athletico-PR", "Bahia", "Fortaleza", "Ceará"
]

# Embaralhar os times
random.shuffle(times)

# Dividir em confrontos (oitavas de final)
oitavas = [(times[i], times[i + 1]) for i in range(0, len(times), 2)]

print("Oitavas de final:")
for idx, jogo in enumerate(oitavas, 1):
    print(f"Jogo {idx}: {jogo[0]} x {jogo[1]}")
