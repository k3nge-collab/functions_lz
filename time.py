def t(h, m, s):
  total = h * 3600 + m * 60 + s
  return total
h = int(input("Введите часы: "))
m = int(input("Введите минуты: "))
s = int(input("Введите секунды: "))
result = t(h, m, s)
print("Всего секунд:", result)