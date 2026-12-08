a = input()
c1 = float(input())
c2 = float(input())
while a != "стоп":
    if a == "+":
        print(c1 + c2)
    elif a == "-":
        print(c1 - c2)
    elif a == "*":
        print(c1 * c2)
    elif a == "**":
        print(c1 ** c2)
    elif a == "//" or a == "/" or a == "%":
        if c2 == 0:
            print("На 0 делить нельзя!")
        else:
          if a == "%":
              b = c1 % c2
              print(round(b, 2))
          if a == "/":
              b = c1 / c2
              print(round(b,2))
          if a == "//":
              b = c1 // c2
              print(round(b,2))
    else:
        print("Неверный знак операции!")
    a = input()
    if a == "стоп":
        break
    c1 = float(input())
    c2 = float(input())
