#Tipo de dados padroes

# Números inteiros (int) são usados para representar valores inteiros, sem parte decimal.
# Números de ponto flutuante (float) são usados para representar valores com parte decimal.

# usando o operador de adição (+) para somar dois números inteiros
print(2 + 2)    

print (65*"=") # só para separar os exercícios

# o underline, só serve para facilitar a leitura de números em milhares, milhões, bilhões...
print (type(100_000_000)) # "type" mostra o tipo do dado

print(type(50.0))

print (65*"=") 

# se a operação for entre um inteiro e um float, o resultado será um float
print(10 + 5.5)
print(type(10 + 5.5))

print (65*"=")

# Operadores aritméticos
print(2**3) 
print(type(2**3)) # sem float 
print(type(2.0**3)) # com float

print (65*"=")

"""
Tipo "complexo" são números complexos, que possuem uma parte real e uma parte imaginária.
A parte imaginária é representada pela letra "j" ou "J" e é usada principalmente em cálculos científicos 
e de engenharia.
A parte real e a parte imaginária são ambas representadas como números de ponto flutuante (float).

"""
# Exemplo de número complexo
num_complexo = 3 + 4
print(num_complexo)
print(type(num_complexo))

# Outro exemplo de número complexo

w = 2 + 5
print(w)
print(type(w))

print (65*"=") # só para separar os exercícios

"""
Tipo "booleano" (bool) representa valores lógicos, que podem ser apenas Verdadeiro (True) ou Falso (False).
Eles são frequentemente usados em estruturas de controle de fluxo, como condicionais e loops.
"""
print (10 > 5)  # Isso é Verdadeiro (True
print(type(10 > 5))
print (10 < 5)  # Isso é Falso (False)
print(type(10 < 5))