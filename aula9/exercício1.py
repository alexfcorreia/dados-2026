numeros = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)


quantidade = len(numeros)

print("Quantidade de elementos:", quantidade)


maior = max(numeros)

print("Maior número:", maior)


menor = min(numeros)

print("Menor número:", menor)


soma = sum(numeros)

print("Soma:", soma)


media = sum(numeros) / len(numeros)

print("Média:", media)


quantidade_pares = 0

for numero in numeros:
    
    if numero % 2 == 0:
        
        quantidade_pares += 1

print("Quantidade de pares:", quantidade_pares)

quantidade_impares = 0

for numero in numeros: 

    if numero % 2 != 0:

        quantidade_impares += 1

print("Quantidade de impares:", quantidade_impares)


maiores_20 = 0

for numero in numeros:

    if numero > 20:

        maiores_20 += 1

print("Números maiores que 20:", maiores_20)


menores_10 = 0

for numero in numeros:

    if numero < 10:

        menores_10 += 1

print("Números menores que 10:", menores_10)
