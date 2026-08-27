ton = 1000
oz = 28.35

massa = float(input('Qual a quantidade de massa? '))
un_med = input('Qual a unidade de medida utilizada? ')

if un_med == 'kg':
    c_ton = massa / ton
    c_oz = massa / oz

    print('O kg:{:.2f} em toneladas é {:.2f} e em onças é {:.2f}'.format(massa, c_ton, c_oz))
elif un_med == 'ton':
    c_kg = ton * massa 
    c_oz = ton * massa / oz

    print('O tonelada:{:.2f} em kg é {:.2f} e em onças é {:.2f}'.format(massa, c_kg, c_oz))
elif un_med == 'oz':
    c_kg = massa * oz
    c_ton = massa * oz / ton
    
    print('O oz:{:.2f} em kg é {:.2f} e em toneladas é {:.2f}'.format(massa, c_kg, c_ton))
else:
    print('ERRO! escolha entre: kg, ton ou oz')