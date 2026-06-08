import random
import string

def generate_random_string(length):
    #Генерирует случайную строку из букв нижнего регистра заданной длины
    return ''.join(random.choices(string.ascii_lowercase, k=length))
