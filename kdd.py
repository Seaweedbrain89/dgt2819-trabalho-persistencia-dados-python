import time

# lista onde vão ficar as palavras
palavras = []

# lendo o arquivo
with open("loremipsum.txt", "r") as f:
    for linha in f:
        partes = linha.split()
        for p in partes:
            palavras.append(p)

print("Quantidade de palavras:", len(palavras))


# bubble sort
def bubble(lista):
    lista = lista.copy()
    for i in range(len(lista)):
        for j in range(len(lista) - 1):
            if lista[j] > lista[j + 1]:
                temp = lista[j]
                lista[j] = lista[j + 1]
                lista[j + 1] = temp
    return lista


# selection sort
def selection(lista):
    lista = lista.copy()
    for i in range(len(lista)):
        menor = i
        for j in range(i + 1, len(lista)):
            if lista[j] < lista[menor]:
                menor = j
        lista[i], lista[menor] = lista[menor], lista[i]
    return lista


# sort nativo
inicio = time.time()
lista1 = palavras.copy()
lista1.sort()
fim = time.time()

print("\nSort nativo:", lista1[:10])
print("Tempo:", fim - inicio)


# bubble
inicio = time.time()
lista2 = bubble(palavras)
fim = time.time()

print("\nBubble:", lista2[:10])
print("Tempo:", fim - inicio)


# selection
inicio = time.time()
lista3 = selection(palavras)
fim = time.time()

print("\nSelection:", lista3[:10])
print("Tempo:", fim - inicio)


# salvando resultado (usei o sort pq foi mais rápido)
with open("resultado.txt", "w") as f:
    for item in lista1:
        f.write(item + "\n")

print("\nArquivo salvo.")