################################################################
# Descrição: Escrever um programa que leia duas matrizes A e B
# do tipo vetor com elementos do tipo STRING, sendo a matriz A
# com 10 elementos e a matriz B com 15 elementos. Construir
# uma matriz C, sendo essa a junção das matrizes A e B.
# Desta forma, a matriz C deve ter a capacidade de armazenar
# 25 elementos. Apresentar os elementos da matriz C em
# ordem decrescente.
#
# Parâmetros de entrada: 10 strings para a matriz A e
# 15 strings para a matriz B.
#
# Valores de saída: Elementos da matriz C, contendo a junção
# das matrizes A e B, em ordem decrescente.
#
# Autor: Samuel Guimarães Amorim
################################################################

A = []
for i in range(10):
    txt = str(input(f'Digite o {i+1}° texto: '))
    A.append(txt)

B = []
for i in range(15):
    txt = str(input(f'Digite o {i+1}° texto: '))
    B.append(txt)

C = A + B

C.sort(reverse=True)

print(f"Matriz A: {A}")
print(f"Matriz B: {B}")
print(f"Matriz C: {C}")