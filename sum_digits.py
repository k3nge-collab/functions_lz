def sd(num):
  s = 0  
  for d in str(num):
    s = s + int(d) 
  return s
n = int(input("Введите число: "))
r = sd(n)
print("Сумма цифр:", r)