usuario = {"nombre": "admin", "password": "1234", "saldo": 130000}
productos = {"Remera HESO Oversize ": 30000, "Buzo HESO Oversize ": 62000, "Strap HESO ": 15000}
stock = {"Remera HESO Oversize": 2, "Buzo HESO Oversize": 1, "Strap HESO": 3}
disponibles = {"Remera HESO Oversize", "Buzo HESO Oversize", "Strap HESO"}

def login(user, password):
    intentos = 0
    while intentos < 3:
        u = input("Usuario: ")
        p = input("Contraseña: ")
        if u == user and p == password:
            return True
        else:
            intentos = intentos + 1
            print("Datos incorrectos")
    return False

def ver_productos():
    print("\nProductos: ", disponibles)
    print("Precios: ", productos)
    print("Stock: ", stock)
    print("Saldo: ", usuario["saldo"])

def comprar():
    producto = input("Producto: ").lower()
    if producto in disponibles:
        if stock[producto] > 0:
            if usuario["saldo"] >= productos[producto]:
                usuario["saldo"] = usuario["saldo"] - productos[producto]
                stock[producto] = stock[producto] - 1
                print("Compra exitosa")
            else:
                print("No alcanza el saldo")
        else:
            print("Sin stock")
    else:
        print("Producto no existe")

def cargar_saldo():
    monto = int(input("Monto a cargar: "))
    if monto > 0:
        usuario["saldo"] = usuario["saldo"] + monto
        print("Saldo actualizado: ", usuario["saldo"])
    else:
        print("Monto inválido")

# _____________________________________________________________________________

# Programa principal
print("Te damos la bienvenidos a HESO ;) ")
if login(usuario["nombre"], usuario["password"]):
    opcion = ""
    while opcion != "4":
        print("\n1. Ver Productos: ")
        print("2. Comprar: ")
        print("3. Cargar saldo:")
        print("4. Salir: ")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
            ver_productos()
            
        elif opcion == "2":
            comprar()
        
        elif opcion == "3":
            cargar_saldo()
        
        elif opcion == "4":
            print("Gracias por pasarte por HESO!")
            
        else:
            print("Opción inválida")
else:
    print("Acceso bloqueado")