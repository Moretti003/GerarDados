from CPF import GeradorCPF
from GDate import Informations
from Gsenha import senha_gerada

geradorCPF = GeradorCPF()
cpf = geradorCPF.main()

geradorNomes = Informations()
pai, mae, filho, email = geradorNomes._montagemNome()

senha = senha_gerada()

geradorCPF._limparTela()
print('-'*50)
print(f'{'GERADOR DE DADOS PESSOAIS':^50}\n')
print(f'| Nome do Pai: {pai}')
print(f'| Nome do Mãe: {mae}\n')

print(f'| Nome do Filho(a): {filho}')
print(f'| CPF: {cpf}')
print(f'| E-mail: {email}')
print(f'| Senha: {senha}')