################################################################
# Descrição: Construir um programa que leia 15 elementos
# numéricos inteiros em uma matriz A de uma dimensão do tipo
# vetor. Construir uma matriz B de mesmo tipo e dimensão,
# em que cada elemento seja o fatorial do elemento
# correspondente armazenado na matriz A. Apresentar os
# elementos da matriz B ordenados de forma crescente.
#
# Parâmetros de entrada: 15 números inteiros.
#
# Valores de saída: Elementos da matriz B contendo os
# fatoriais, ordenados de forma crescente.
#
# Autor: Samuel Guimarães Amorim
################################################################

A = []
B = []

for i in range(15):
    numero = int(input(f"Digite o {i+1}° número: "))
    A.append(numero)

for numero in A:
    fatorial = 1

    for i in range(1, numero + 1):
        fatorial *= i

    B.append(fatorial)

B.sort()

print(f"Matriz A: {A}")
print(f"Matriz B em ordem crescente: {B}")