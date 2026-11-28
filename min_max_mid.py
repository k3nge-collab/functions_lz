def analyze(nums):
  low = nums[0]  # Минимальное число
  high = nums[0]  # Максимальное число
  s = 0  # Сумма 
  k = 0  # количество 
  for x in nums:  # считаем сумму, количество, минимум и максимум
    s = s + x
    k = k + 1
    if x < low:
      low = x
    if x > high:
      high = x
  avg = s / k  #считаем среднее
  near = nums[0]  # ищем ближайшее к среднему
  for x in nums:
    d1 = x - avg
    if d1 < 0:
      d1 = -d1
    d2 = near - avg
    if d2 < 0:
      d2 = -d2
    if d1 < d2:
      near = x
  return low, high, near
a = [10, 4, 25, 8, 13]
mn, mx, nr = analyze(a)
print("Список:", a)
print("Минимальное:", mn)
print("Максимальное:", mx)
print("Ближайшее к среднему:", nr)