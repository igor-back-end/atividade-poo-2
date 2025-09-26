# O uso do laço while serve para garantir que o usuário selecione um tipo de triângulo válido

while True:
    print('\n1 - Equilátero')
    print('2 - Isóceles')
    print('3 - Escaleno')

    res = input('\nSelecione um tipo de triângulo: ')

    if res == '1':
        print('\nOs seguintes pontos formam um triângulo equilátero:')
        print('A(0,0)')
        print('B(2,0)')
        print('C(1,√3)')
        break
    elif res == '2':
        print('\nOs seguintes pontos formam um triângulo isóceles:')
        print('A(0,0)')
        print('B(4,0)')
        print('C(2,3)')
        break
    elif res == '3':
        print('\nOs seguintes pontos formam um triângulo escaleno:')
        print('A(0,0)')
        print('B(4,0)')
        print('C(1,3)')
        break
    else:
        print('\nOpção inválida!')



