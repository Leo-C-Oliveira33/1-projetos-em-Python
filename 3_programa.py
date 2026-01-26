# Criando sistema de vendas simples

#variáveias

hanburguer = 10.50
batata_frita = 4.00
refrigerante = 3.00

#entrada de dados

quantidade_hanburguer = int(input('Digite a quantidade de hanburgueres desejados: '))
quantidade_batata_frita = int(input('Digite a quantidade de batatas fritas desejadas: '))
quantidade_refrigerante = int(input('Digite a quantidade de refrigerantes desejados: '))

#processamento
preco_total= (hanburguer * quantidade_hanburguer) + (batata_frita * quantidade_batata_frita) + (refrigerante * quantidade_refrigerante)

#saída de dados
print('O preço total da compra é: R$',preco_total)
print('Obrigado pela preferência! Volte sempre!')



