import json

try:
    with open("inventario.json", "r") as archivo:
        inventario = json.load(archivo)
except FileNotFoundError:        

    inventario = {}
    
def guardar_inventario():
    with open("inventario.json", "w") as archivo:
        json.dump(inventario, archivo, indent=4)
            

while True:
    print("\n=== SISTEMA DE INVENTARIO ===")
    print("1. Agregar producto")
    print("2. Mostra inventario")
    print("3. Buscar producto")
    print("4. Eliminar producto")
    print("5. Actualizar producto")
    print("6. Salir")
    
    opcion = input("Selecciona una opcion: ")
    
    if opcion == "1":
        
        nombre = input("Nombre del producto: ")
        
        if nombre in inventario:
            print("⚠️ El producto ya existe.")
        else:
             
            try:
                cantidad = int(input("Cantidad: "))
                precio = float(input("Precio: "))
                categoria = input("Categoria: ")
                
                if cantidad < 0 or precio < 0:
                    print("Cantidad y precio deben ser positivos.")
                else:
                    
                    inventario[nombre] = {
                        "cantidad": cantidad,
                        "precio": precio,
                        "categoria": categoria
                    }
                    
                    guardar_inventario()
                    print("Producto agregado correctamente.")
                    
            except ValueError: 
                print("⚠️ Debes ingresar valores numericos validos.")       
        
    elif opcion == "2":
        
        if not inventario:
            print("El innventario esta vacio.")
            
        else: 
                   
            print("\n=== INVENTARIO ===")
            
            total_productos = len(inventario)
            valor_total = 0
            
            producto_mas_caro = None
            precio_mas_alto = 0
        
            for producto, datos in inventario.items():
            
                print(f"Producto: {producto}")
                print(f"Cantidad: {datos['cantidad']}")
                print(f"Precio: ${datos['precio']}")
                print(f"Categoria: {datos['categoria']}")
                
                if datos["cantidad"] < 5:
                    print("⚠️🐧🤺 Stock bajo")
                    
                print("-" * 20)
            
                valor_total += datos["cantidad"] * datos["precio"]
            
                if datos["precio"] > precio_mas_alto:
                  precio_mas_alto = datos["precio"]
                  producto_mas_caro = producto
                
            print("\n=== RESUMEN ===")
            print(f"Total productos: {total_productos}")
            print(f"Valor total del inventario: ${valor_total:.2f}") 
            print(f"Producto mas caro: {producto_mas_caro}")  
            print(f"Precio mas alto: ${precio_mas_alto}")     
                
    elif opcion =="3":
        
        if not inventario:
            print("El inventario esta vacio.")
            
        else: 
            
            nombre = input("Ingrese el nombre del producto: ")
            
            if nombre in inventario:
            
                print(f"Producto: {nombre}")
                print(f"Cantidad: {inventario[nombre]['cantidad']}")
                print(f"Precio: ${inventario[nombre]['precio']}")
                print(f"Categoria: {inventario[nombre]['categoria']}")
            
            else:
                print("Producto no encontrado.")
                 
    elif opcion =="4":
         
        if not inventario:
            print("El inventario esta vacio.")
            
        else:
            
            nombre = input("Ingrese producto a eliminar: ") 
        
            if nombre in inventario:
                del inventario[nombre]
                guardar_inventario()
                
                print("🤺🐧⚠️😭 producto eliminado correctamente.")
            else:
                print("Producto no encontrado.")
            
    elif opcion =="5":
        
        if not inventario:
            print("El innventario esta vacio.")
            
        else:
            
            nombre = input("Ingrese el nombre del producto a actualizar: ")
       
            if nombre in inventario:
         
                try:   
                    nueva_cantidad = int(input("Nueva cantidad: "))
                    nuevo_precio = float(input("Nuevo precio: "))
                    nueva_categoria = input("Nueva categoria: ")
                    
                    if nueva_cantidad < 0 or nuevo_precio < 0:
                        print("⚠️ Cantidad y precio deben ser positivos.")
                    
                    else:
                            
                        inventario[nombre]["cantidad"] = nueva_cantidad
                        inventario[nombre]["precio"] = nuevo_precio
                        inventario[nombre]["categoria"] = nueva_categoria
                    
                        guardar_inventario()
                    
                        print("😍💰😃😍💵 producto actualizado correctamente.")
            
                except ValueError:
                    print("😭⚠️👽😱 Datos invalidos.")
                
            else:
                print("Producto no encontrado.")                   
               
    elif opcion =="6":            
        print("Saliendo...")
        break 
    
    else:
        print("opcion no valida.")       
        