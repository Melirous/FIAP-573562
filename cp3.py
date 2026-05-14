temperaturas = [
    [28, 31, 34, 33],
    [25, 27, 29, 28],
    [32, 35, 36, 34],
    [24, 26, 25, 27]
]
medias = []
temperat = []

for linha in temperaturas:
    medias.append(sum(linha) / len(linha))
    contador = 0
    for temp in linha:
        if temp >= 33:
            contador += 1
    temperat.append(contador)

for linha in range(len(temperaturas)):
    print(f"Sala {linha+1}")
    print(f"Media: {medias[linha]}")
    print(f"Registros críticos: {temperat[linha]}\n")

critica = 0
for i in temperat:
    if i > critica:
        critica = i

print(f"Sala com maior risco: Sala {critica}")