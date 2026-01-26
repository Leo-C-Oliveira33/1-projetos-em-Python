# Conversões de tipos de dados e expressões em Python

# Solicitação de entrada do usuário, via notas:

"""
nota_1 = float (input('Por gentileza, digite sua primeira nota: '))
nota_2 = float (input('Por gentileza, digite sua segunda nota: '))
nota_3 = float (input('Por gentileza, digite sua terceira nota: '))

# Calculando a média das notas:
media = (nota_1 + nota_2 + nota_3) / 3

# Retornando a média ao usuário:
print (f'Sua média final é: {media:.1f}') # :.1f limita a saída a 1 casa decimal

"""

interiro = input('insira um n° inteiro ')
flutuante = input('insira um n° ponto flutuante ')
booleano = input("insira um valor booleano (True ou False): ")

booleano = booleano.lower()  
booleano = booleano == 'True'  # Converte a string para booleano

interiro = int(interiro)  # Converte a string para inteiro
flutuante = float(flutuante)  # Converte a string para ponto flutuante

print(f'O tipo primitivo de {interiro} é {type(interiro)}')
print(f'O tipo primitivo de {flutuante} é {type(flutuante)}')
print(f'O tipo primitivo de {booleano} é {type(booleano)}')