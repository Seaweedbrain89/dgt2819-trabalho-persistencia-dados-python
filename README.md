# Trabalho Prático - Persistência de Dados com Python

Este projeto foi desenvolvido como parte da disciplina **DGT2819 - Persistência de Dados com Python**.

O objetivo deste trabalho é aplicar conceitos fundamentais da linguagem Python, com foco na manipulação de dados, leitura e escrita de arquivos e implementação de algoritmos de ordenação.

---

## Objetivos do projeto

* Realizar a ordenação de dados utilizando listas em Python
* Implementar os algoritmos de ordenação Bubble Sort e Selection Sort
* Utilizar o método nativo de ordenação da linguagem (`sort`)
* Ler dados a partir de um arquivo externo
* Escrever dados em um novo arquivo
* Comparar o desempenho entre diferentes métodos de ordenação

---

## Estrutura do projeto

O projeto está organizado nos seguintes arquivos:

* `array.sort.py` – demonstra a ordenação de listas utilizando o método nativo
* `bubble.sort.py` – implementação do algoritmo Bubble Sort
* `selection.sort.py` – implementação do algoritmo Selection Sort
* `ler.txt.py` – leitura de dados a partir de um arquivo de texto
* `escrever.txt.py` – escrita de dados em arquivo externo
* `kdd.py` – arquivo principal que integra todas as funcionalidades
* `loremipsum.txt` – arquivo de entrada utilizado para leitura
* `resultado.txt` – arquivo gerado com as palavras ordenadas

---

## Funcionamento do projeto principal

O arquivo `kdd.py` realiza as seguintes etapas:

1. Leitura de um arquivo de texto
2. Separação do conteúdo em palavras
3. Armazenamento das palavras em uma lista
4. Ordenação das palavras utilizando três métodos diferentes:

   * Método nativo (`sort`)
   * Bubble Sort
   * Selection Sort
5. Medição do tempo de execução de cada método
6. Gravação do resultado ordenado em um novo arquivo

---

## Como executar o projeto

Para executar os arquivos, é necessário ter o Python instalado no computador.

No terminal, dentro da pasta do projeto, execute:

```bash
python array.sort.py
python bubble.sort.py
python selection.sort.py
python ler.txt.py
python escrever.txt.py
python kdd.py
```

---

## Considerações finais

Durante o desenvolvimento foi possível observar diferenças significativas de desempenho entre os métodos de ordenação.

O método nativo da linguagem apresentou melhor desempenho, enquanto os algoritmos Bubble Sort e Selection Sort foram úteis para fins de aprendizado e compreensão da lógica de ordenação.

---

## Autor

Felipe
