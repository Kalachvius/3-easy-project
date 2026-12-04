num1 = float(input("Введите первое число: "))
op = input("Введите операцию (+, -, /, *): ")
num2 = float(input("Введите второе число: "))
if op == '+':
    print(num1 + num2)
elif op == '-':
    print(num1 - num2)
elif op == '*':
    print(num1 * num2)
elif op == '/':
    if num2 != 0:
        print(num1 / num2)
    else:
        print("Ошибка: деление на ноль!")
else:
    print("Неверная операция")