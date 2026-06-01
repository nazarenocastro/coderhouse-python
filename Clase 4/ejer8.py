def evaluar(nota):
    
    if nota >= 6:
        return "Aprobado"
    elif nota >= 4:
        return "Recupera"
    else:
        return "Desaprobado"
    
print(evaluar(5))