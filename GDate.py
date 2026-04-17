import requests
import random

class Informations:
    def __init__(self):
        self.url = 'https://servicodados.ibge.gov.br/api/v3/nomes/2022/localidade/0/ranking/'
        self.sexo = random.choice(['f', 'm'])
        self.email = random.randint(0, 1001)

    
    def _requesitiaJson(self, categoria='nome', sexo=None):
        pagina = random.randint(1, 10)
        
        if categoria == 'nome':
            url_montada = f'{self.url}{categoria}?page={pagina}&sexo={sexo}'
        else:
            url_montada = f'{self.url}{categoria}?page={pagina}&sexo={sexo}'

        try:
            req = requests.get(url_montada)
            if req.status_code == 200:
                dados = req.json()
                lista_dados = [item['nome'] for item in dados['items']]
                lista_nomes = random.choice(lista_dados)
                return lista_nomes        
            else:
                print(f'| Erro na requisição !')
        except Exception as erro:
            print(f'| Erro inesperado na requisição: {erro}')
            return ''
    
    
    def _montagemNome(self):
        nome_pai = self._requesitiaJson('nome', 'm')
        sobrenome_p1 = self._requesitiaJson('sobrenome')
        sobrenome_p2 = self._requesitiaJson('sobrenome')
        pai = f'{nome_pai} {sobrenome_p1} {sobrenome_p2}'.title()

        nome_mae = self._requesitiaJson('nome', 'f')
        sobrenome_m1 = self._requesitiaJson('sobrenome')
        sobrenome_m2 = self._requesitiaJson('sobrenome')
        mae = f'{nome_mae} {sobrenome_m1} {sobrenome_m2}'.title()

        if self.sexo == 'f':
            dados = self._requesitiaJson('nome', self.sexo)
            filha = f'{dados} {sobrenome_m2} {sobrenome_p2}'.title()
            email = f'{dados}{sobrenome_p2}{self.email}@gmail.com'.lower()
            return pai, mae, filha, email

        else:
            dados = self._requesitiaJson('nome', self.sexo)
            filho = f'{dados} {sobrenome_m2} {sobrenome_p2}'.title()
            email = f'{dados}{sobrenome_p2}{self.email}@gmail.com'.lower()
            return pai, mae, filho, email


