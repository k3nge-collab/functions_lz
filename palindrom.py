def c(s):
  s = s.lower().replace(" ", "")
  if s == s[::-1]:
    return True
  else:
    return False
text = input("Введите строку: ")
if c(text):
  print("Это палиндром")
else:
  print("Это не палиндром")