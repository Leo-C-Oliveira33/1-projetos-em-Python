# Converções entre tipos de dados em Python

"""
Em Python, é possível converter entre diferentes tipos de dados usando funções embutidas.
As conversões mais comuns são entre inteiros (int), números de ponto flutuante (float) e strings (str).
"""

# Exemplos de conversões:

# Leitura de dados 
idade_str = "29"
altura_str = "1.73"


# Converção dos tipos de dados
idade = int(idade_str)  # Converte string para inteiro
altura = float(altura_str)  # Converte string para float


# Processamento dos dados
mensagem1 = "Idade: " + str(idade) + ", Altura: " + str(altura)  # Converte inteiro e float para string

#ou 
mensagem2 = f"Idade: {idade}, Altura: {altura}"  # Usando f-strings para formatação


# f-strings permitem incorporar expressões dentro de strings, facilitando a formatação

# Exibição dos dados
print(mensagem1)
print(mensagem2)
