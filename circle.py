import math
def c(r):
  l = 2 * math.pi * r
  a = math.pi * (r**2)
  return l, a 
r = float(input("Введите радиус: "))
l, a = c(r)  
print("Длина окружности:", round(l, 2))
print("Площадь круга:", round(a, 2))