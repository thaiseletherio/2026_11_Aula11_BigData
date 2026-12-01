# saldo = 1000 MINHA SOLUÇÃO
# print('\nSaque a partir de R$10')
# print(40*"=")

# try:
#     saque = float(input('Quanto você quer sacar? ')) 
#     if saque < 10.0:
#             print('O valor mínimo de saque é R$10')
        
#     elif saque > 1000:
#         print('Saldo insuficiente')

#     else:
#         saldo_restante = saldo - saque
#         print(f'Saldo Restante = R$ {saldo_restante}')

# except Exception as e:
#     print (f'Erro inesperado! {e}')

# finally:
#     print ('\nOperação encerrada')

#-------------------------------------------------------------------------#

print ("""
=================================
        CAIXA ELETRÔNICO
=================================
""")

try:
    saldo = 1000
    saque = float(input('informe o valor do saque: '))

except ValueError:
    print(f'Erro: Informe apenas números')

except KeyboardInterrupt:
    print(f'Erro: Operação Cancelada pelo usuário')

else:
    if saque > saldo:
        print('\nSaldo Insuficiente')

    elif saque < 10:
        print('\nO valor precisa ser maior que R$10')
    else:
        saldo -= saque
        print('Saque realizado')
        print(f'Saldo restante: {saldo}')
    
finally:
    print('\nOperação Finalizada')