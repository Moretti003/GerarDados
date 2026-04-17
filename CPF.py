import random
import os

class GeradorCPF:
    def __init__(self):
        self.base = [random.randint(0, 9) for _ in range(9)]

    def _limparTela(self):
        return os.system('cls' if os.name == 'nt' else 'clear')

    def _calculaDigitos(self, pesos):
        calc_um = sum([x * y for x, y in zip(range(pesos, 1, -1), self.base)])
        calc_dois = 11 - (calc_um % 11)
        digito_verificador = 0 if calc_dois >= 10 else calc_dois
        return digito_verificador
    
    def _addBase(self):
        self.base.append(self._calculaDigitos(10))
        self.base.append(self._calculaDigitos(11))

    def _montadorCpf(self):
        self._addBase()
        cpf_sujo = ''.join(map(str, self.base))
        cpf_limpo = f'{cpf_sujo[0:3]}.{cpf_sujo[3:6]}.{cpf_sujo[6:9]}-{cpf_sujo[9:]}'
        return cpf_limpo

    def main(self):
        return self._montadorCpf()


