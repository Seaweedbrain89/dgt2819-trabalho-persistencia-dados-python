def bubbleSort(array):
    n = len(array)

    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

numeros = [45, 12, 78, 3, 56, 89, 23, 1, 67, 34, 90, 11, 5, 2, 99]

print("Original:", numeros)

bubbleSort(numeros)

print("Ordenado:", numeros)