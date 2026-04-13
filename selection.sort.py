numeros = [45, 12, 78, 3, 56, 89, 23, 1, 67, 34, 90, 11, 5, 2, 99]

print("Original:", numeros)

for i in range(len(numeros)):
    menor = i

    for j in range(i + 1, len(numeros)):
        if numeros[j] < numeros[menor]:
            menor = j

    numeros[i], numeros[menor] = numeros[menor], numeros[i]

print("Ordenado:", numeros)