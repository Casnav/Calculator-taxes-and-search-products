productos = {}

#Pedir datos al usuario
print("\n--- AGREGAR UN PRODUCTO ---")
while True:
    nombre = input("Nombre del producto a agregar (o 'salir' para terminar): ")
    
    if nombre.lower() == 'salir':
        break
    #Pedir informacion al usuario
    precio_base = float(input("Precio base del producto: "))
    categoria = input("Categoría del producto: ")
#Agregar al diccionario
    productos[nombre] = {
        'precio_base': precio_base,
        'categoria': categoria
}

print(f"Producto '{nombre}' agregado correctamente")
print(f"    Precio: ${precio_base}")
print(f"    Categoria: {categoria}")
print("-" * 20)

#Mostrar resultado final
print("\n--- PRODUCTOS AGREGADOS ---")
for nombre, datos in productos.items():
    
    print(f"{nombre}")
    print(f"    Precio base: ${datos['precio_base']}")
    print(f"    Categoría: {datos['categoria']}")
    print("-" * 20)
