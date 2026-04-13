texto = list()

# Adicionando frases
texto.append("Linha 1: Olá mundo")
texto.append("Linha 2: Python é top")
texto.append("Linha 3: Persistência de dados")

# Criando e escrevendo no arquivo
with open("texto.txt", "w") as arquivo:
    for linha in texto:
        arquivo.write(linha + "\n")

print("Arquivo criado com sucesso!")