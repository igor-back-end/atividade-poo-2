import math

def dist(a, b):
    return round(math.hypot(a[0]-b[0], a[1]-b[1]), 6)

def area_triangulo(p,q,r):
    return abs(p[0]*(q[1]-r[1]) + q[0]*(r[1]-p[1]) + r[0]*(p[1]-q[1])) / 2

def area_poligono(pts):
    s = 0
    for i in range(len(pts)):
        x1,y1 = pts[i]
        x2,y2 = pts[(i+1)%len(pts)]
        s += x1*y2 - x2*y1
    return abs(s)/2

opc = input("Deseja inserir 3 ou 4 pontos? (3/4): ").strip()
if opc not in ("3","4"):
    print("Escolha inválida."); raise SystemExit

n = int(opc)
pts = []
for i in range(1, n+1):
    x = float(input(f"X do {i}º ponto: "))
    y = float(input(f"Y do {i}º ponto: "))
    pts.append((x,y))

if n == 3:
    if area_triangulo(pts[0], pts[1], pts[2]) == 0:
        print("Não forma um triângulo (pontos colineares).")
    else:
        d1 = dist(pts[0], pts[1]); d2 = dist(pts[0], pts[2]); d3 = dist(pts[1], pts[2])
        if d1 == d2 == d3:
            print("Triângulo equilátero")
        elif d1 == d2 or d1 == d3 or d2 == d3:
            print("Triângulo isósceles")
        else:
            print("Triângulo escaleno")
else:

    if area_poligono(pts) == 0:
        print("Não forma nada (área ~ 0).")
    else:
        s = [dist(pts[i], pts[(i+1)%4]) for i in range(4)]
        diag1 = dist(pts[0], pts[2]); diag2 = dist(pts[1], pts[3])

        if s[0]==s[1]==s[2]==s[3] and diag1==diag2:
            print("Quadrado")

        elif s[0]==s[2] and s[1]==s[3] and diag1==diag2:
            print("Retângulo")
        else:
            print("Quadrilátero (simples)")
