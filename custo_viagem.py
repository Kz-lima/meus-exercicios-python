
distancia = float(input("distância da viagem (km): "))
consumo = float(input("consumo do carro (km por litro): "))
preco = float(input("preço do combustível (R$ por litro): "))

litros = distancia / consumo
custo = litros * preco

print("custo aproximado da viagem R$ {:.2f} na viagem.".format(custo))
                                                                                                                                                                      