productos = {}

# Función para mostrar UN producto
def mostrar_producto(nombre, datos):
    print(f"📦 {datos['nombre']}")
    print(f"   Precio sin IVA: ${datos['precio_sin_iva']:.2f}")
    print(f"   IVA (16%): ${datos['iva']:.2f}")
    print(f"   Precio con IVA: ${datos['precio_con_iva']:.2f}")
    print(f"   Categoría: {datos['categoria']}")
    print("-" * 35)

# Función para mostrar TODOS los productos
def mostrar_todos_productos():
    if not productos:
        print("📭 No hay productos registrados.")
        return
    
    print(f"\n{'='*50}")
    print(f"📋 LISTA COMPLETA DE PRODUCTOS ({len(productos)} productos)")
    print(f"{'='*50}")
    
    for nombre, datos in productos.items():
        mostrar_producto(nombre, datos)

# Función para mostrar productos por categoría
def mostrar_por_categoria():
    if not productos:
        print("📭 No hay productos registrados.")
        return
    
    # Agrupar por categoría
    categorias = {}
    for nombre, datos in productos.items():
        categoria = datos['categoria']
        if categoria not in categorias:
            categorias[categoria] = []
        categorias[categoria].append(datos)
    
    print(f"\n{'='*50}")
    print("🏷️  PRODUCTOS POR CATEGORÍA")
    print(f"{'='*50}")
    
    for categoria, productos_cat in categorias.items():
        print(f"\n📁 {categoria.upper()} ({len(productos_cat)} productos):")
        for producto in productos_cat:
            print(f"   • {producto['nombre']} - ${producto['precio_con_iva']:.2f}")

# Función para mostrar resumen estadístico
def mostrar_estadisticas():
    if not productos:
        print("📭 No hay productos para mostrar estadísticas.")
        return
    
    total_productos = len(productos)
    total_iva = sum(producto['iva'] for producto in productos.values())
    total_ventas = sum(producto['precio_con_iva'] for producto in productos.values())
    
    print(f"\n{'='*50}")
    print("📊 ESTADÍSTICAS GENERALES")
    print(f"{'='*50}")
    print(f"📦 Total de productos: {total_productos}")
    print(f"💰 Total en ventas: ${total_ventas:.2f}")
    print(f"🏛️  Total de IVA: ${total_iva:.2f}")
    
    # Producto más caro
    mas_caro = max(productos.values(), key=lambda x: x['precio_con_iva'])
    print(f"💎 Producto más caro: {mas_caro['nombre']} (${mas_caro['precio_con_iva']:.2f})")

# Función principal con menú
def menu_mostrar_productos():
    while True:
        print(f"\n{'='*50}")
        print("👀 ¿CÓMO QUIERES VER LOS PRODUCTOS?")
        print(f"{'='*50}")
        print("1. 📋 Ver lista completa")
        print("2. 🏷️  Ver por categoría")
        print("3. 📊 Ver estadísticas")
        print("4. 🔍 Buscar producto específico")
        print("5. ↩️  Volver al menú principal")
        
        opcion = input("\nSelecciona una opción: ")
        
        if opcion == "1":
            mostrar_todos_productos()
        elif opcion == "2":
            mostrar_por_categoria()
        elif opcion == "3":
            mostrar_estadisticas()
        elif opcion == "4":
            buscar_producto()
        elif opcion == "5":
            break
        else:
            print("❌ Opción no válida. Intenta de nuevo.")

# Función para buscar producto específico
def buscar_producto():
    if not productos:
        print("📭 No hay productos registrados.")
        return
    
    nombre_buscar = input("🔍 Ingresa el nombre del producto a buscar: ")
    
    if nombre_buscar in productos:
        print(f"\n✅ Producto encontrado:")
        mostrar_producto(nombre_buscar, productos[nombre_buscar])
    else:
        print(f"❌ Producto '{nombre_buscar}' no encontrado.")
        
        # Mostrar sugerencias
        sugerencias = [nombre for nombre in productos.keys() if nombre_buscar.lower() in nombre.lower()]
        if sugerencias:
            print(f"💡 ¿Quizás quisiste decir: {', '.join(sugerencias)}?")

# ========== PROGRAMA PRINCIPAL ==========
def main():
    # Aquí iría tu código para agregar productos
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

# Ejecutar el programa
if __name__ == "__main__":
    main()