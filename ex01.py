################################################################
# Descrição: Escrever um programa que leia 25 elementos (valores
# reais) para temperaturas em graus Celsius e armazene esses
# valores em uma matriz A de uma dimensão do tipo vetor.
# Construir uma matriz B de mesmo tipo e dimensão, em que cada
# elemento da matriz B deve ser a conversão da temperatura em
# graus Fahrenheit do elemento correspondente da matriz A.
# Apresentar os elementos das matrizes A e B.
#
# Parâmetros de entrada: 25 valores reais de temperaturas em
# graus Celsius.
#
# Valores de saída: Elementos das matrizes A (Celsius) e
# B (Fahrenheit).
#
# Autor: Samuel Guimarães Amorim
################################################################
A = []
B = []

for i in range(25):
    tempC = float(input(f"Digite o {i+1}° temperatura(C°) : "))
    A.append(tempC)

for temperatura in A:
    F = (temperatura * 9/5) + 32
    B.append(F)

print(f"A matriz A é: {A}")
print(f"A matriz B é: {B}")
