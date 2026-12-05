################################################################
# Descrição: Elaborar um programa que leia uma matriz A de
# uma dimensão com seis elementos do tipo real. Construir
# uma matriz B, em que cada posição de índice ímpar da matriz
# B deve ser atribuída com um elemento de índice par existente
# na matriz A e cada posição de índice par da matriz B deve
# ser atribuída com um elemento de índice ímpar existente
# na matriz A. Apresentar os elementos das duas matrizes.
#
# Parâmetros de entrada: 6 números reais.
#
# Valores de saída: Elementos das matrizes A e B, sendo B
# formada pela troca dos elementos de índices pares e ímpares.
#
# Autor: Samuel guimarães Amorim
################################################################

A = []
for i in range(6):
    num = float(input(f"Digite o {i+1}° número: "))
    A.append(num)

B = []
for i in range(6):
    if i % 2 == 0:
        B.append(A[i + 1])
    else:
        B.append(A[i - 1])

print(f"Matriz A: {A}")
print(f"Matriz B: {B}")