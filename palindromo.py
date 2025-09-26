parar = True

while parar:
    numero = input("Digite um número inteiro: ")
    numeros = list(numero)

    tamanho = len(numeros)

    for i in range(tamanho):
        if (numeros[i] == '0'):
            numeros[i] = ''
        else:
            break

    numero = ''.join(numeros)

    if not numero.isdigit():
        print("Erro: você deve digitar um número inteiro\n")
    else:
        if numero == numero[::-1]:
            print(f"{numero} é um número palíndromo.")
        else:
            print(f"{numero} não é um número palíndromo.")
        parar = False
