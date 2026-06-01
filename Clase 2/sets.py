# Coleccion de datos

# Que no permite un set?

# - No permite duplicados

# - No tiene orden

# + Es rapido para buscar elementos

# numeros = {1, 2, 3, 4, 5}

# print(numeros)

#_________________________________________
# numeros = {1, 2, 2, 3, 3, 4}

# print(numeros)

#_________________________________________

# set_vacio = set() # {} crear un diccionario, no un set

# print(type(set_vacio))

#_________________________________________

# set con diferentes tipos de datos

# mi_set = {1, "hola", 3.14, True}

# print(mi_set)

#__________________________________________

# mi_set = {1, 2, 3} #esto da error, solo se puede guardar tipos inmutables

# mi_set.add:([4, 5])

#____________________________________________
# Metodo add -> Agregar

# frutas = {"manzana", "banana"}

# frutas.add("naranja")

# print(frutas)
# # Metodo discard, eliminar #mucho cuidado al elemento a borrar, tiene que conincidir igual el nombre.

# frutas.discard("banana")

# print(frutas)

#__________________________________________________

# union de los sets

# a = {1, 2, 3}

# b = {3, 4, 5}

# union = a.union(b)

# print(union)

# # metodo de intersección

# interseccion = a.intersection(b)

# print(interseccion)

#____________________________________________________

# numeros = [1, 2, 2, 3, 4, 4, 5]

# sin_duplicados = set(numeros)

# resultado = list(sin_duplicados)

# print(resultado)

#___________________________________________________

# lista1 = [1, 2, 3, 4]

# lista2 = [3, 4, 5, 6]

# set1 = set(lista1)

# set2 = set(lista2)

# comunes = set1.intersection(set2)

# print(comunes)

#____________________________________________________

#diccionario -> clave, valor


# print(persona["nombre"])

# persona["edad"] = 34

# print(persona)

# print(persona.get("nombre"))

# print(persona.get("altura", "no existe su altura"))

# claves = persona.keys()

# print(claves)

# persona = {
#     "nombre": "Nazareno",
#     "edad": 33,
#     "ciudad": "cba"
#     }

# items = persona.items()

# print(items)

# Para la semana que viene, van a buscar  Metodos Update y pop (tirar codigo)

#_____________________________________________________

# alumnos = {"Lucas", "Micaela", "Tomas", "Julieta"}

# print("Lucas" in alumnos)

# print("Sofia" in alumnos)

# cantidad = len(alumnos)

# print(cantidad)

#__________________________________________________________________________

# alumnos_inscriptos = {"Lucas", "Micaela", "Tomas", "Julieta"}
# alumno_buscado = "Martina"
# if alumno_buscado in alumnos_inscriptos:
#     print("El aluno está inscripto")
# else:
#     print("El alumno no está inscripto")

#_______________________________________________________________________

# persona = {
#     "nombre": "Nazareno",
#     "edad": 33,
#     "ciudad": "cba"
#     }

# edad_buscada = "edad"

# if edad_buscada in persona:
#     print("la edad existe")
#     print("Edad:" , persona[edad_buscada])
# else: 
#     print("edad no existe")    

#________________________________________________________________________

# deportes = {"futbol", "natacion", "tenis"}

# nuevo_deporte = "taekwon-do"

# if nuevo_deporte in deportes:
#     print("ese deporte ya esta cargado")
    
# else:
#     deportes.add(nuevo_deporte)
    
#     print("deporte agregado satisfactoriamente")
#     print(deportes)    


