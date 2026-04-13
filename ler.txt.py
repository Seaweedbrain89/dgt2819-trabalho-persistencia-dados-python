# Abrindo o arquivo
arquivo = open("loremipsum.txt", "r")

# Lendo tudo
conteudo = arquivo.read()
print("Conteúdo completo:\n", conteudo)

# Volta pro início do arquivo
arquivo.seek(0)

# Primeira linha
print("Primeira linha:", arquivo.readline())

# Volta de novo
arquivo.seek(0)

# 3 primeiros caracteres
print("3 primeiros caracteres:", arquivo.read(3))

arquivo.close()

# Forma correta (with)
with open("loremipsum.txt", "r") as arq:
    print("\nUsando WITH:\n", arq.read())