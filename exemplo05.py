print('\nMédia de Produção por Funcionários: ')

try:
    total_produtos = float(input('Vendidos: '))
    vendedores = int(input('Qtd de Vendedores: '))
    media = total_produtos / vendedores

except Exception as e: #e é o nome de uma variável invendade, pode usar qlq uma
    print(f'Erro inesperado! {e}')

else:
    print(40*"=")
    print(f'Média: {media}')

finally:
    print('Operação finalizada.')

print('\nPrograma encerrado.')