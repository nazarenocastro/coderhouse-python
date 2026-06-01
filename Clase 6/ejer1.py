# class Usuario:
#     def __init__(self, nombre, edad, vip):
#         self.nombre = nombre
#         self.edad = edad
#         self.vip = vip
        
    
#     def verificar_acceso(self):
#         if self.edad >= 18 and self.vip == True:
#             print("Acceso VIP permitido")
#         elif self.edad >= 18:
#             print("Acceso normal")
#         else:
#             print("Acceso denegado")
            

# u1 = Usuario("Nazareno", 25, True)
# u2 = Usuario("Martina", 17, False)

# u1.verificar_acceso()
# u2.verificar_acceso()



# class SaldoInsuficiente(Exception):
#     pass

# class Cuenta:
#     def __init__(self, titular, saldo):
#         self.titular = titular
#         self.saldo = saldo
    
#     def retirar(self, monto):
#         if monto <= 0:
#             raise ValueError("El monto debe ser positivo")
#         if monto > self.saldo:
#             raise SaldoInsuficiente("Saldo Insuficiente")
        
#         self.saldo = self.saldo - monto
        
#         print("Retiro realizado")
#         print("Saldo restante:", self.saldo)
        
# cuenta = Cuenta("Nazareno", 50000)

# try:
    
#     cuenta.retirar(50000)
    
# except ValueError as e:
    
#     print(e)

# except SaldoInsuficiente as e:
#     print(e)   
    


# class Alumno:
    
#     def __init__(self, nombre):
#         self.nombre = nombre
#         self.notas = []
    
#     def agregar_nota(self, nota):
#         if nota < 0 or nota > 10:
#             raise ValueError("La nota debe ser entre 0 y 10")
        
#         self.notas.append(nota)
    
#     def promedio(self):
#         total = sum(self.notas)
#         cantidad = len(self.notas)
#         return total / cantidad
    
#     def estado(self):
#         if self.promedio() >= 6:
#             return "Aprobado"
#         else:
#             return "Desaprobado"
        
# nombre = input("Ingrese nombre del alumno: ")

# alumno = Alumno(nombre)

# continuar = "si"

# while continuar == "si":
#     try:
        
#         nota = float(input("Ingrese una nota: "))
        
#         alumno.agregar_nota(nota)
        
#     except ValueError as e:
        
#         print("Error: ", e)
        
#     continuar = input("¿Desea agregar otra nota? ").lower()
    
# print("\nAlumno", alumno.nombre)
# print("Notas:", alumno.notas)
# print("Promedio:", alumno.promedio())
# print("Estado:", alumno.estado())


class ServicioInvalido(Exception):
    pass

class Cliente:
    def __init__(self, nombre, empresa, telefono):
        self.nombre = nombre
        self.empresa = empresa
        self.telefono = telefono
    
    
class Servicio:
    def __init__(self, nombre, precio):
        if precio <= 0:
            raise ValueError("El precio debe ser mayor que 0")
        self.nombre = nombre
        self.precio = precio
        
class Cotización:
    def __init__(self, cliente):
        self.cliente = cliente
        self.servicios = []
        self.total = 0
        self.categorias = set()
        
    def agregar_servicio(self, servicio, categoria):
        self.servicios.append(servicio)
        self.total = self.total + servicio.precio
        self.categoria.add(categoria)
    
    def aplicar_descuento(self, porcentaje):
        if porcentaje < 0 or porcentaje > 100:
            raise ValueError("Descuento inválido")

        descuento = self.total * porcentaje / 100
        
        self.total = self.total - descuento
    def aplicar_iva(self):
        iva = self.total * 0.21
        self.total = self.total + iva
    
    def mostrar_resumen(self):
        print("\n==========Cotización==========")
        print("Cliente:", self.cliente.nombre)
        print("Empresa:", self.cliente.empresa)
        print("Teléfono:", self.cliente.telefono)
        print("\SERVICIOS AGREGADOS:")
        
        for servicio in self.servicios:
            print(
                "-",
                servicio.nombre,
                "$",
                servicio.precio
            )
            
 
                
            
        print("\nCategorías utilizadas:")
        print(self.categorias)
        print("\nTotal final: $", self.total)
        
def mostrar_servicios(servicios):
    print("\n=====Servicios Especiales")
    
    for nombre, datos in servicios.items():
        
        print(
            nombre,
            "- Precio:",
            datos["objeto"].precio,
            "- Categoría:",
            datos["categoria"]
        )    