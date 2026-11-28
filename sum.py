def s(n):
  total = 0 
  for num in n:
    total = total + num
  return total
m = [2, 24, 7, 6, 2,20,2009,2011]
result = s(m)
print("Список:", m)
print("Сумма всех чисел:", result)