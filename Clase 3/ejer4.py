stock = {
    "guantes": 3
}

cantidad = 0

while cantidad < 5:
    cantidad = cantidad + 1
    print ("Intento de compra: " , cantidad)
    if stock ["guantes"]> 0:
        stock["guantes"] = stock["guantes"] - 1
        print("Compra realizada con éxito")
        
    else:
        print( "Estoy sin stock")
        break


