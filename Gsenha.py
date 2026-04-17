import string
import random

def senha_gerada():
    alfabeto = string.ascii_letters + string.digits + string.punctuation
    senha = random.choices(alfabeto, k=10)
    return ''.join(senha)

