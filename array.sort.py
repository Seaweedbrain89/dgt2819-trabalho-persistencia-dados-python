numeros = [45, 12, 78, 3, 56, 89, 23, 1, 67, 34, 90, 11, 5, 2, 99]

print("Original:", numeros)

# Crescente
numeros.sort()
print("Crescente:", numeros)

# Decrescente
numeros.sort(reverse=True)
print("Decrescente:", numeros)

# Strings
dados = ["Felipe", "2000-01-01", "12345678900", "MG123456"]

dados.sort()
print("Strings crescente:", dados)

dados.sort(reverse=True)
print("Strings decrescente:", dados)