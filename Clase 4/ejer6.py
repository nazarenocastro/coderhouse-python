def pedir_numero():
    
    numero = -1
    
    while numero < 0:
        
        numero = int(input("Ingrese un número positivo: "))
        
    return numero

num = pedir_numero()

print("Número Válido: ", num)

