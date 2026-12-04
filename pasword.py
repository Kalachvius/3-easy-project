import random

chars = 'abcdefghijklmnopqrstuvwyzABCDEFJHIJKLMNOPQRSTUVWYZ1234567890!@#$%^&*'
length = int(input('Введите длину пароля: '))
password = ''.join(random.choices(chars, k=length))
print('Сгенерированный пароль:', password)