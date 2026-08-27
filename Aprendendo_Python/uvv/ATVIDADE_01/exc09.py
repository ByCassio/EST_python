libra = 7.03
dolar = 5.17

valor = float(input('Qual a quantidade de dinheiro você tem? '))
moeda = input('Qual a moeda utilizada? ')

if moeda == 'real':
    c_dolar = valor/dolar
    c_libra = valor/libra

    print('O real:{:.2f} em dolar é {:.2f} e em libra é {:.2f}'.format(valor, c_dolar, c_libra))
elif moeda == 'dolar':
    c_real = valor * dolar
    c_libra = valor * dolar / libra

    print('O dolar:{:.2f} em real é {:.2f} e em libra é {:.2f}'.format(valor, c_real, c_libra))
elif moeda == 'libra':
    c_real = valor * libra
    c_dolar = valor / libra * dolar

    print('O libra:{:.2f} em real é {:.2f} e em dolar é {:.2f}'.format(valor, c_real, c_dolar))
else:
    print('ERRO! escolha entre: real, dolar ou libra')