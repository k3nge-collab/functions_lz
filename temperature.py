def celsius_to_fahrenheit(c):
  f = c * 1.8 + 32
  return f 
tc = float(input("Введите температуру в градусах Цельсия: "))
tf = celsius_to_fahrenheit(tc)
print("Температура по Фаренгейту:", round(tf, 1))