entrada = input('Informe o horario de entrada (ex: xx:xx): ')
saida = input('Informe o horario de saida (ex: xx:xx): ')

pt_ent = entrada.split(':') #a função split divide/quebra uma string em partes!
pt_sai = saida.split(':') #a função split divide/quebra uma string em partes!

e_hora = int(pt_ent[0])
e_min = int(pt_ent[1])

s_hora = int(pt_sai[0])
s_min = int(pt_sai[1])

min_entrada = e_hora * 60 + e_min
min_saida = s_hora * 60 + s_min

dif_entre = (min_saida - min_entrada)
bloco = dif_entre//30

if dif_entre <= 30:
    print(f'Você está à apenas {dif_entre} minutos, ainda está isento de pagar!')
else:
    valor = (bloco * 5)
    print(f'O valor a ser pago é: {valor}')
