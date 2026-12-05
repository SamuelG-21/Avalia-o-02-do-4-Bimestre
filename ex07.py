################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B
# do tipo vetor com 15 elementos inteiros cada. Construir duas
# outras matrizes C e D de mesmo tipo. Cada elemento da matriz
# C deve ser o somatório do elemento correspondente da matriz A,
# e cada elemento da matriz D deve ser o fatorial do elemento
# correspondente da matriz B. Em seguida construir uma matriz E,
# que deve conter a diferença dos elementos das matrizes C e D
# com a soma dos elementos das matrizes A e B. Apresentar os
# elementos da matriz E em ordem crescente.
#
# Parâmetros de entrada: 15 números inteiros para a matriz A
# e 15 números inteiros para a matriz B.
#
# Valores de saída: Elementos da matriz E, contendo os
# resultados das operações, em ordem crescente.
#
# Autor: Samuel Guimarães Amorim
################################################################

A = []
B = []
C = []
D = []
E = []

for i in range(15):
    numero = int(input(f"Digite o {i+1}° número da matriz A: "))
    A.append(numero)

for i in range(15):
    numero = int(input(f"Digite o {i+1}° número da matriz B: "))
    B.append(numero)

for i in range(15):
    C.append(A[i] + B[i])

    fatorial = 1

    for j in range(1, B[i] + 1):
        fatorial *= j

    D.append(fatorial)

for i in range(15):
    resultado = (C[i] - D[i]) - (A[i] + B[i])
    E.append(resultado)

E.sort()

print(f"Matriz A: {A}")
print(f"Matriz B: {B}")
print(f"Matriz C: {C}")
print(f"Matriz D: {D}")
print(f"Matriz E em ordem crescente: {E}")