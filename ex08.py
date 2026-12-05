################################################################
# Descrição: Elaborar um programa que leia uma matriz A de
# uma dimensão com dez elementos inteiros. Construir uma
# matriz C de duas dimensões com três colunas, sendo a
# primeira coluna da matriz C formada pelos elementos da
# matriz A somados com 5, a segunda coluna formada pelo
# cálculo do fatorial de cada elemento correspondente da
# matriz A e a terceira e última coluna pelos quadrados dos
# elementos correspondentes da matriz A. Apresentar a matriz C.
#
# Parâmetros de entrada: 10 números inteiros.
#
# Valores de saída: Matriz C com três colunas contendo
# os elementos de A somados com 5, seus fatoriais e seus
# quadrados.
#
# Autor: Samuel Guimarães Amorim
################################################################

A = []
C = []

for i in range(10):
    numero = int(input(f"Digite o {i+1}° número: "))
    A.append(numero)

for numero in A:
    linha = []

    soma = numero + 5
    linha.append(soma)

    fatorial = 1

    for i in range(1, numero + 1):
        fatorial *= i

    linha.append(fatorial)

    quadrado = numero ** 2
    linha.append(quadrado)

    C.append(linha)

print("Matriz A:", A)
print("Matriz C:")

for linha in C:
    print(linha)