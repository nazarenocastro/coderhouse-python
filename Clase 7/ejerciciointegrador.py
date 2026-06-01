# class SaldoInsuficiente(Exception):
#     pass

# class Persona:
#     def __init__(self, nombre, apellido, mail, telefono):
#         self.nombre = nombre
#         self.apellido = apellido
#         self.mail = mail
#         self.telefono = telefono
        
# class Usuario:
#     def __init__(self, nombre, password, saldo):
#         self.nombre = nombre
#         self.password = password
#         self.saldo = saldo
            
# class Producto: 
#     def __init__(self, nombre, precio, stock, descripcion):
#         self.nombre = nombre
#         self.precio = precio
#         self.stock = stock
#         self.descripcion = descripcion
        
#     def comprar(self, usuario):
        
#         if self.stock <=0:
#             print("No hay mas stock de este producto, vuelve al menu para ver otros! ")
#             return
#         if usuario.saldo < self.precio:
            
#             raise SaldoInsuficiente("No alcanza el saldo")
        
#         usuario.saldo = usuario.saldo - self.precio
        
#         self.stock = self.stock - 1
        
#         print("Compra exitosa")
            
# class Venta:
#     def __init__(self, cliente, vendedor, total):
#         self.cliente = cliente
#         self.vendedor = vendedor
#         self.producto = []
#         self.total = total
#--------------------------------------------------------------------------------------------------------

class SaldoInsuficiente(Exception):
    pass

class Usuario:
    
    def __init__(self, nombre, password, saldo):
        self.nombre = nombre
        self.password = password
        self.saldo = saldo
        

class Producto:
    
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
        
    def comprar(self, usuario):
        
        if self.stock <=0:
            print("Sin stock")
            return
        
        if usuario.saldo < self.precio:
            
            raise SaldoInsuficiente("No alcanza el saldo")
        
        usuario.saldo = usuario.saldo - self.precio
        
        self.stock = self.stock - 1
        
        print("Compra exitosa")
        
def login(usuario):
    
    intentos = 0
    
    while intentos < 3:
        
        u = input("Usuario: ")
        p = input("Contraseña: ")
        
        if u == usuario.nombre and p == usuario.password:
            return True
        else:
            intentos = intentos +1
            print ("Error de login")        
    return False


usuario = Usuario("lauta", "1234", 130000)

termo = Producto("termo", 10000, 33)

bombilla = Producto("bombilla", 20000, 33)

ventilador = Producto("ventilador", 35000, 19)

productos = {
    "termo" : termo,
    "bombilla" : bombilla,
    "ventilador" : ventilador
}

print("Te damos la bienvenida a Multirubro")

if login(usuario):
    
    opcion = ""
    
    while opcion != "3":
        
        print("\n1. Ver productos")
        print("2. Comprar")
        print("3. Clientes")
        print("4. Ventas")
        print("5. Salir")
        
        opcion = input("Opción: ")
        
        if opcion == "1":
        
            for nombre, prod in productos.items():
                
                print(nombre, "- Precio: ", prod.precio, "- Stock: ", prod.stock)
                
            print("Saldo:", usuario.saldo)
            
        elif opcion == "2":
            
            nombre = input("Producto: ").lower()
            
            try:
                
                productos[nombre].comprar(usuario)
                
            except KeyError:
                print("Producto no existe")
                
            except SaldoInsuficiente as e:
                print("Error: ", e)
     
        elif opcion == "5":
            print("Hasta luego, que vuelvas pronto")
            
        else:
            print("Opción invalida")
            
else:
    print("Acceso bloqueado")
