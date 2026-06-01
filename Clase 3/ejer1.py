usuario = {
    "nombre": "nazareno",
    "edad": 23,
    "activo": True
}

if usuario["edad"] >= 18 and usuario["activo"] == True:
    print("Acceso completo")
    
elif usuario["edad"] >= 18 and usuario["activo"] == False:
    print("Acceso ilimitado")
    
else:
    print("Acceso denegado")