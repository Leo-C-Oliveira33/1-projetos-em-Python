# Estruturas de decisão com if, elif e else

print ("**** INDICATIVO DE VACINAÇÃO PARA CRIANÇAS ****\n")

print('Cadastro\n')
nome = (input('Digite o nome da criança: \n'))
idade = eval(input('Digite a idade da criança (anos): \n'))
if idade <= 5:
    print('A',nome, 'tem',idade,'anos e deve ser vacinada')
    print('Procure o posto de saúde mais próximo.')
elif idade > 5:
    print('A',nome, 'tem',idade,'anos e já ultrapassou a idade para ser vacinada.')
else:
    print('Idade inválida. Por favor, insira uma idade válida.')
#print('A crinaça já ultrapassou a idade de vacinação.')
print('A vacinação só ocorrerá daqui a 3 meses.')
print('Informe-se novamente neste prazo.\n')
print('Até a próxima!')
