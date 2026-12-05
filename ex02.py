################################################################
# Descrição: Construir um programa que leia uma matriz A de
# uma dimensão do tipo vetor com 30 elementos do tipo inteiro.
# Ao final do programa, apresentar a quantidade de valores
# pares e ímpares existentes na referida matriz.
#
# Parâmetros de entrada: 30 números inteiros.
#
# Valores de saída: Quantidade de números pares e ímpares
# existentes na matriz A.
#
# Autor: Samuel Guimarães Amorim
################################################################
A = []

pares = 0
impares = 0

for i in range(30):
    numero = int(input(f"Digite o {i+1}° número: "))
    A.append(numero)

for numero in A:
    if numero % 2 == 0:
        pares += 1
    else:
        impares += 1

print(f"Matriz A: {A}")
print(f"Quantidade de pares: {pares}")
print(f"Quantidade de ímpares: {impares}")