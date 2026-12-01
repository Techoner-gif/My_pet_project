##Кальтулятор с циклом while
while True:
    try:
        num1 = float(input("Введите число "))
        num2 = float(input("Введите число "))
        n = input("Введите действие ")
        if n == "exit":
            break
        if n == "+":
         print(num1 + num2) 
        elif n == "*":
         print(num1 * num2) 
        elif n == "-":
         print(num1 - num2) 
        elif n == "/":
         print(num1 / num2) 
        elif n == "**":
         print(num1 ** num2) 
        elif  n == "//":
         print(num1 // num2) 
    except ValueError:
        print("Вы ввели что-то не так")
    except ZeroDivisionError:
        print("На ноль делить нельзя")