try:
    x = 5 / 1
except ZeroDivisionError:
    print("На ноль делить нельзя")
except ValueError:
    print("Вы ввели что-то не то")
finally:
    print("Ответ:", x)