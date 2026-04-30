km = float(input('A distância da viagem em KM '))
if km > 200:
    viagem = km * 0.50
else:
    viagem = km * 0.45
print('O preço da viagem é: {}R$'.format(viagem))