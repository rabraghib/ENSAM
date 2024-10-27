def pattern(num):
  l = int((2*num)**0.5)
  max_chars = len(str(num))
  for i in range(l):
    for j in range(l - i):
      if num < 0:
        print("")
        return
      print(str(num).rjust(max_chars, ' '), end = " ")
      num-= 1
    print("")

pattern(54)