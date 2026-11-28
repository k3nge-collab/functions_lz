def isp(n):
  if n <= 1:
    return False
  for i in range(2, n):
    if n % i == 0:
      return False
  return True
num = int(input("Введите целое число: "))
if isp(num):
  print("Число простое")
else:
  print("Число не является простым")