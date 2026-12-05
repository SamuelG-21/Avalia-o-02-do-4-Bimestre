################################################################
# Descrição: Elaborar um programa que leia duas matrizes A e B
# de uma dimensão do tipo vetor com dez elementos inteiros
# cada. Construir uma matriz C de mesmo tipo e dimensão que
# seja formada pela soma dos quadrados de cada elemento
# correspondente das matrizes A e B. Apresentar a matriz C
# em ordem decrescente.
#
# Parâmetros de entrada: 10 números inteiros para a matriz A
# e 10 números inteiros para a matriz B.
#
# Valores de saída: Elementos da matriz C, formados pela
# soma dos quadrados correspondentes, em ordem decrescente.
#
# Autor: Samuel Guimarães Amorim
################################################################

A = []
B = []

for i in range(10):
    num = int(input(f"Digite o {i+1}° número: "))
    A.append(num)

for j in range(10):
    num = int(input(f"Digite o {j+1}° número: "))
    B.append(num)

C = []

for i in range(10):
    elemento = (A[i] ** 2) + (B[j] ** 2)
    C.append(elemento)

C.sort(reverse=True)

print(f"Matriz C em ordem decrescente: {C}")