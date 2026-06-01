







#try:
    
#     numero = int(input("Numero: "))
    
#     print(numero)
    
# except:
    
#     print("Error")
    
# finally:
#     print("Fin del programa")
    

#------------------------------------------------------------------------

# def validar_edad(edad):
    
#     if edad < 0:
        
#         raise ValueError("La edad no puede ser negativa")
#     return edad

# try:
    
#     validar_edad(-5)
    
# except ValueError as e:
    
#     print("Error:", e)

#------------------------------------------------------------------------

# class SaldoInsuficiente(Exception):
#     pass

# def retirar(saldo, monto):
    
#     if monto > saldo:
        
#         raise SaldoInsuficiente("No hay suficiente saldo")
    
#     return saldo - monto

# try:
    
#     retirar(1000, 2000)
    
    
# except SaldoInsuficiente as e:
    
#     print("Error personalizado:", e)
    
#---------------------------------------------------------------------    
    
# class Persona:
    
#     def __init__(self, nombre, edad):
        
#         self.nombre = nombre
#         self.edad = edad
        
# p1 = Persona("Nazareno", 25)

# print(p1.nombre)
# print(p1.edad)

#-----------------------------------------------------------------------

# class Persona:
    
#     def __init__(self, nombre):
#         self.nombre = nombre
        
#     def saludar(self):
        
#         print("Hola, soy ", self.nombre)
        
# p = Persona("Martina")

# p.saludar()

#------------------------------------------------------------------------

# class Producto:
    
#     def __init__(self, nombre, precio, stock):
        
#         self.nombre = nombre
#         self.precio = precio
#         self.stock = stock
        
    
#     def comprar(self):
        
#         if self.stock > 0:
            
#             self.stock = self.stock -1
            
#             print("Compra realizada")
            
#         else:
#             print("Sin stock")
            

# p1 = Producto("guantes", 10000, 2)
# p2 = Producto("casco", 30000, 1)

# p1.comprar()
# p2.comprar()

#--------------------------------------------------------------------
            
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


usuario = Usuario("admin", "1234", 30000)

guantes = Producto("guantes", 10000, 5)

casco = Producto("casco", 20000, 3)

productos = {
    "guantes" : guantes,
    "casco" : casco
}

print("Te damos la bienvenida a la tienda")

if login(usuario):
    
    opcion = ""
    
    while opcion != "3":
        
        print("\n1. Ver productos")
        print("2. Comprar")
        print("3. Salir")
        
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
        elif opcion == "3":
            print("Hasta luego")
            
        else:
            print("Opción invalida")
            
else:
    print("Acceso bloqueado")
    
                
                
                
    
    
    
    
        
    
                    
        
            
    
        
    
    
  