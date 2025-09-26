import math

def distancia(x1, y1, x2, y2, x3, y3):
    d1 = math.dist((x1, y1), (x2, y2))
    d2 = math.dist((x1, y1), (x3, y3))
    d3 = math.dist((x2, y2), (x3, y3))
    return d1, d2, d3

x1 = float(input('Digite o valor de X do 1º ponto: '))
y1 = float(input('Digite o valor de Y do 1º ponto: '))
x2 = float(input('Digite o valor de X do 2º ponto: '))
y2 = float(input('Digite o valor de Y do 2º ponto: '))
x3 = float(input('Digite o valor de X do 3º ponto: '))
y3 = float(input('Digite o valor de Y do 3º ponto: '))

det = (x1 * y2 + y1 * x3 + x2 * y3) - (x3 * y2 + y3 * x1 + x2 * y1)

if det == 0:
    print('Não forma um triângulo, pois os pontos são colineares')
else:
    d1, d2, d3 = distancia(x1, y1, x2, y2, x3, y3)

    if math.isclose(d1, d2) and math.isclose(d2, d3):
        print('Forma um triângulo equilátero')
    elif math.isclose(d1, d2) or math.isclose(d1, d3) or math.isclose(d2, d3):
        print('Forma um triângulo isósceles')
    else:
        print('Forma um triângulo escaleno')
