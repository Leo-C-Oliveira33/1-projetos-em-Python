# Estrutura de repetição for em Python - Exemplo 1: Iterando sobre uma lista

for item in range(2, 9, 3): # Começa em 2, vai até 9 (não inclusivo), pulando de 3 em 3
    print(item)

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 2: Iterando sobre uma sequência de números
for n_1 in range(11):
    print(n_1)

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 3: Tabuada do 5
n_2 = 5

for i in range(1, 11): # de 1 a 10, pois o 11 não é inclusivo
    resultado = n_2 * i # i é o contador que varia de 1 a 10
    print(f"{n_2} x {i} = {resultado}") 

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 4: Iterando sobre uma string
palavra = "Python"
for letra_1 in palavra:
    print(letra_1)

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 5: Contando ocorrências de uma letra em uma string
texto = "programação"
letra_para_contar = "r"
contador = 0

for letra_2 in texto:
    if letra_2 == letra_para_contar:
        contador += 1

print(f"A letra '{letra_para_contar}' aparece {contador} vezes na palavra '{texto}'.")

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 6: Iterando sobre uma lista

nomes = ['Laura', 'Lis', 'Guilherme', 'Enzo', 'Arthur']
for nome in nomes:
    print(nome)

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 7: Somando números em uma lista

numeros = [1, 2, 3, 4, 5]
soma = 0
for numero in numeros:
    soma += numero
print(f'A soma de todos os números é {soma}') 

print(20*'-')

# Estrutura de repetição for em Python - Exemplo 8: Calculando o quadrado de números em uma lista
numeros = [1, 2, 3, 4, 5]
for numero in numeros:
    quadrado = numero ** 2
    print(f'O quadrado de {numero} é {quadrado}')
