def requerir_password(password_correcta):
    def decorador(func):
        def envoltura(*args, **kwargs):
            intento = input("\n[SEGURIDAD] Ingrese la contraseña de administrador para ver el reporte: ")
            if intento == password_correcta:
                return func(*args, **kwargs)
            else:
                print("Acceso denegado. Contraseña incorrecta.")
        return envoltura
    return decorador


print("Configuración del Sistema") 
admin_pass = input("Cree una contraseña para el sistema: ")
inventario = {} # Diccionario

print("Registro de Productos (Escriba fin para terminar)")

while True:
    producto = input("Nombre del producto: ").strip() #strip es para los espacios
    
    if producto.lower() == 'fin':
        break
    
    if producto.isdigit(): #para que los nombres no sean solo números
        print("Error: El nombre del producto debe contener letras, no solo números.")
        continue

    try:
        #decimales
        precio_input = input(f"Precio de {producto}: ")
        precio = float(precio_input)
        
        # no negativos
        if precio < 0:
            print("Error: El precio no puede ser un valor negativo.")
            continue
            
        inventario[producto] = precio
        print(f" {producto.capitalize()} agregado correctamente.")

    except ValueError:
        print(f"Error: '{precio_input}' no es un número válido. Use puntos para decimales.")


@requerir_password(admin_pass)
def generar_reporte(datos):
    if not datos:
        print("No hay productos registrados para generar un reporte.")
        return

    print("------------------------------------------------------------------------------------")
    print("      REPORTE DE INVENTARIO")
    print("------------------------------------------------------------------------------------")

    total_productos = len(datos)
    suma_precios = sum(datos.values())

    for prod, precio in datos.items():
        print(f"• {prod.capitalize()} | ${precio}")

    print("------------------------------------------------------------------------------------")
    print(f"Stock Total: {total_productos} items")
    print(f"Valor Total del Inventario: ${suma_precios}")
    print("------------------------------------------------------------------------------------")


generar_reporte(inventario)
