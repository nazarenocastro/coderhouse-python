usuario = {
    "nombre": "nazareno",
    "password": "1234",
    "saldo": 50000
}

productos = {
    "guantes": 12000,
    "casco": 20000,
    "protector": 18000,
    "canilleras": 15000  
}

stock = {
    "guantes": 3,
    "casco": 2,
    "protector": 1,
    "canilleras": 4 
}

disponible = {"guantes", "casco", "protector", "canilleras"}

intentos = 0

login_exitoso = False

print("Bienvenido al sistema de compras")

while intentos < 3:
    nombre_ingresado = input("Ingrese su usuario: ")
    
    password_ingresada = input("Ingrese su contraseña: ")
    
    if nombre_ingresado == usuario["nombre"] and password_ingresada == usuario["password"]:
        
        print("Login correcto")
        
        login_exitoso = True
        
        break
    
    else:
        
        intentos = intentos + 1
        
        print("Usuario o contraseña incorrectos")
        
        print("Intento número: ", intentos)
        
if login_exitoso == False:
    
    print("Ha superado la cantidad maxima de intentos")
    
    print("Cuenta bloqueada")
    
else:
    
    opcion = ""
    
    while opcion != "3":
        
        print("\n--- Menu principal---")
        print("1. Ver productos")
        print("2. Compras productos")
        print("3. Salir")
        
        opcion = input("Selecccione una opción: ")
        
        if opcion == "1":
            print("\nProducto disponible: ")
            print(disponible)
            
            print("\nLista de precios: ")
            print(productos)
            
            print("\nStock actual: ")
            print(stock)
            
            print("\nSu saldo actual es: ", usuario["saldo"])
        elif opcion == "2":
            producto_elegido = input("Ingrese el nombre del producto que desea comprar: ")
            
            if producto_elegido in disponible:
                
                if stock[producto_elegido] > 0:
                    
                    if usuario["saldo"] >= productos[producto_elegido]:
                        
                        usuario["saldo"] = usuario["saldo"] - productos[producto_elegido]
                        
                        stock[producto_elegido] = stock[producto_elegido]
                        
                        print("Compra realizada con éxito")
                        
                        print("Saldo restante: ", usuario["saldo"])
                        
                        print(" Stock restante de ", producto_elegido, ":", stock[producto_elegido])
                    
                    else:
                        print("Saldo insuficiente para realizar la compra")
                else:
                    print("No hay stock disponible de este producto")
            else:
                print("El producto ingresado no existe")
        elif opcion == "3":
            print("Gracias por usar el sistema")
    else:
        print("Opción invalida. Intente nuevamente FIN")  
        
              
                  
    
                            
                        
                        
                                                                        
                                                        
            
    

        
        