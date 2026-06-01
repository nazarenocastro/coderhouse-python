producto = {
    "nombre": "Teclado TKL",
    "precio": 10000,
    "descuento": 20
}
precio_final = producto["precio"] - (producto["precio"] * producto["descuento"] / 100)
if precio_final > 5000:
    print("Producto premium")
else:
    print("Producto económico")
    
print(precio_final)