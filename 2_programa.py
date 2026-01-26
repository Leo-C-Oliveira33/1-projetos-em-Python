def calcular_expressao():
    # Solicita ao usuário que insira uma expressão matemática
    expressao = input('Digite uma expressão matemática: ')
    
    # Avalia a expressão usando eval
    try:
        resultado = eval(expressao) # Eval é utilizado para avaliar a expressão
        print( 'O resultado é:', resultado )

    except Exception as e: # Captura qualquer erro que possa ocorrer durante a avaliação
        print( 'Erro ao avaliar a expressão:', e )

# Chama a função para executar o programa
calcular_expressao()
# usar como exemplo de expressão matemática: 3 * (4 + 2) - 5 / 2
# resultado esperado: 15.5