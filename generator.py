from random import randint

class Person:
    user_name = 'Динара'
    email = 'deeturenko@yandex.com'
    password = 'dinara123'

class RandomGenerate:
    user_name = 'test'
    email = f'test_user{randint(0, 9999)}@ya.ru'
    password = f'{randint(1000, 9999)}Qwe'