def i(n):
  if n % 2 == 0:
    return True
  else:
    return False
num = int(input("Введите целое число: "))
if i(num):
  print("Число четное")
else:
  print("Число нечетное")