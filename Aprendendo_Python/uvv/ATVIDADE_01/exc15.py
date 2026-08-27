# QUESTÃO - 15 
# Escrever um algoritmo que leia cinco (5) valores inteiros Positivos e distintos (teste e avise ao
# usuário se os valores informados forem iguais) e exiba na saída a média dos números PARES e a
# média dos números ÍMPARES lidos do usuário.

entrada = input('Escreva 5 números inteiros positivos e distintos (X,X,X,X,X): ')
partes = entrada.split(',')

n1 = int(partes[0]) 
n2 = int(partes[1]) 
n3 = int(partes[2]) 
n4 = int(partes[3]) 
n5 = int(partes[4]) 

caixa_par = 0
qnt_par = 0

caixa_impar = 0
qnt_impar = 0

numeros = [n1, n2, n3, n4, n5]

if len(set(numeros)) == 5: # compara se há 5 numeros distintos! melhor do que if n1 == n2 or n1 == n3...
    if all(x > 0 for x in numeros): # verifica se TODOS os numeros são positivos! melhor que if n1 > 0, if n2 > 0...
        for valor in numeros:
            if valor % 2 == 0:
                caixa_par = caixa_par + valor
                qnt_par = qnt_par + 1
            else:
                caixa_impar = caixa_impar + valor
                qnt_impar = qnt_impar + 1

            if qnt_par > 0:
                    media_par = caixa_par / qnt_par
            else:
                media_par = 0
            if qnt_impar > 0:
                media_impar = caixa_impar / qnt_impar
            else: 
                media_impar = 0       

        print('A media é de pares é: {:.2f} e a media de impares é {:.2f}'.format(media_par, media_impar))
    else:
        print('Não há 5 numeros positivos!')
    
else:
    print('Não há 5 numeros distintos!')







   
