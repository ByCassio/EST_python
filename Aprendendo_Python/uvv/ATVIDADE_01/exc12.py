massa = float(input('Informe o seu peso em kg: '))
altura = float(input('Informe o sua altura em metros: '))

imc = massa / altura ** 2

if imc < 18.5:
    print('O seu imc é {:.2f}, está classificado em Magreza'.format(imc))
elif imc <25:
    print('O seu imc é {:.2f}, está classificado em Saudável'.format(imc))
elif imc < 30:
    print('O seu imc é {:.2f}, está classificado em Sobrepeso'.format(imc))
elif imc < 35:
    print('O seu imc é {:.2f}, está classificado em Obesidade Grau I'.format(imc))
elif imc < 40:
    print('O seu imc é {:.2f}, está classificado em Obesidade Grau II (Severa)'.format(imc))
else:
    print('O seu imc é {:.2f}, está classificado em Obesidade Grau III (Mórbida)'.format(imc))
