# print('\nMédia de Produção por Funcionários: ')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de Vendedores: '))

#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError: 
#     print('\nErro! Informe apenas números.') 

    #--------------------------------------------------------------------------#

# print('\nMédia de Produção por Funcionários: ')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de Vendedores: '))
#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except ValueError: 
#     print('\nErro! Informe apenas números.') 

# except  ZeroDivisionError: 
#     print('\nErro! Qtd de Vendedores não pode ser zero.') 

#--------------------------------------------------------------------------------#

# print('\nMédia de Produção por Funcionários: ')
# print(40*"=")

# try:
#     total_produtos = float(input('Vendidos: '))
#     vendedores = int(input('Qtd de Vendedores: '))
#     media = total_produtos / vendedores
#     print(f'Média: {media}')

# except (ValueError, ZeroDivisionError): # aqui é uma forma de colocar os dois erros ao mesmo tempo
#     print('Erro! Digite apenas números. Não digite zero para Vendedores ') 

#---------------------------------------------------------------------------------#

print('\nMédia de Produção por Funcionários: ')
print(40*"=")

try:
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Qtd de Vendedores: '))
    media = total_produtos / vendedores
    print(f'Média: {media}')

except (ValueError, ZeroDivisionError):
    print('Erro! Digite apenas números. Não digite zero para Vendedores ') 

except KeyboardInterrupt:
    print('\nPrograma encerrado pelo usuário.')