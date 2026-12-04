import random

number = random.randint(1, 100)
guess = None
while guess != number:
    guess = int(input("Угадайте число от 1 до 100: "))
    if guess < number:
        print("Больше!")
    elif guess > number:
        print("Меньше!")
print("Поздравляю, вы угадали!")