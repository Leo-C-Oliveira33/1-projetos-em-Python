# Estrutura de repetição while em Python
"""
print("*** Sistema em While ***")
print (25*'-')

palavra = input("Entre com uma palavra: \n")

while palavra != "sair":
    palavra = input('Digite "sair" para encerrar o laço: \n')
print("Você saiu do laço while.\n")
print("*** FIM DO PROGRAMA ***")
print (25*'-')
"""
#---------------------------------------------------------------------

# While laço infinito com break
"""
print("*** Sistema em While com Break ***")
print (25*'-')

while True:
   print('loop')
   palavra = input('Entre com uma palavra:')
   if palavra == 'sair':
      break
print('Você digitou sair e agora está fora do laço while.')
"""
#----------------------------------------------------------------------

# Exemplo com break em laços aninhados
"""
print("*** Sistema em While com Break em Laços Aninhados ***")
print (25*'-')

while True:
    print (' Você esta no primeiro laço!')
    opcao1 = input('Digitite SIM para sair dele: \n')
    if opcao1.upper() == 'SIM':
        break # Sai do primeiro laço

    else:
        while True:
            print(' Você esta no segundo laço!')
            opcao2 = input('Digite SAIR para sair dele: \n')
            if opcao2.upper() == 'SAIR':
                break # Sai do segundo laço
        print('Você saiu do segundo laços.\n')
print('Você saiu do primeiro laço')

print("\n")
print("Você saiu de todos os laços.")
print("*** FIM DO PROGRAMA ***")
print (25*'-')
"""
#----------------------------------------------------------------------
# Exemplo com else em laço while
"""
print("*** Sistema em While com Else ***")
print (25*'-')

for num in range(1, 11):
    if num == 5:
        break
    else:
        print(num)
print('Laço encerrado')
print("*** FIM DO PROGRAMA ***")
print (25*'-')
"""
#---------------------------------------------------------------------
# Exemplo com pass em laço while
print("*** Sistema em While com Pass ***")
print (25*'-')
for num in range(1, 11):
    if num % 2 == 0:
        pass # Não faz nada para números pares
    else:
        print(num)
print('Laço encerrado')
print("*** FIM DO PROGRAMA ***")
print (25*'-')
#---------------------------------------------------------------------


