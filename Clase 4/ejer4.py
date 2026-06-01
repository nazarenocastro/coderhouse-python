cursos = {"python", "java", "c++"}

def existe_curso(nombre):
    
    if nombre in cursos:
        return "Existe"
    else:
        return "No existe"
    
print(existe_curso("python"))
print(existe_curso("java"))

    