numeros = {1, 2, 3, 4, 5}

contador = 0

while contador <6:
    contador = contador + 1
    if contador == 3:
        continue
    
    if contador == 5:
        break
    
    if contador == 4:
        pass
    
    print(contador)