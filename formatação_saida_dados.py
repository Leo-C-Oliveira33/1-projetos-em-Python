"""
formatação de saída de dados, permitendo controlar como as informações são exibidas ao usuário.
Exemplos de formatação incluem:
- Alinhamento de texto (esquerda, direita, centro)
- Definição de largura fixa para colunas
- Formatação de números (decimais, porcentagens, moeda)
- Uso de caracteres especiais (como tabulações e quebras de linha)
"""

# Exemplo simples de formatação de saída

# Variáveis de exemplo
nome = "Alice"
idade = 30
altura = 1.75

# Formatação usando f-strings (Python 3.6+) tem a vantagem de ser mais legível
print(f"Nome: {nome} | Idade: {idade} anos | Altura: {altura:.2f} m") 
print("-" * 40) # Separador

# Formatação usando o método format() (compatível com versões anteriores do Python)
print("Nome: {} | Idade: {} anos | Altura: {:.2f} m".format(nome, idade, altura)) 
print("-" * 40) # Separador

# Formatação usando o operador % (antigo, mas ainda funcional)
print("Nome: %s | Idade: %d anos | Altura: %.2f m" % (nome, idade, altura))
print("-" * 40) # Separador

# Alinhamento e largura fixa 
print(f"{'Nome':<10} | {'Idade':^10} | {'Altura':>10}") # Cabeçalho com alinhamento
print(f"{nome:<10} | {idade:^10} | {altura:>10.2f}") # Dados com alinhamento
print("-" * 40) # Separador

# Formatação de números
numero = 1234567.89123
print(f"Número original: {numero}")
print(f"Número com 2 casas decimais: {numero:.2f}")
print(f"Número com separador de milhar: {numero:,.2f}")     
print(f"Número em notação científica: {numero:.2e}")
print(f"Número como porcentagem: {numero:.2%}")
print("-" * 40) # Separador

# Uso de caracteres especiais
print("Linha 1\nLinha 2\n\tLinha 3 com tabulação")
print("-" * 40) # Separador

