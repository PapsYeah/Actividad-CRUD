class Producto:
    def __init__(self, codigo, nombre, precio, cantidad, categoria):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad
        self.categoria = categoria


class SistemaInventario:
    def __init__(self):
        self.productos = []

    def registrar_producto(self):
        codigo = input("Codigo: ").strip()
        if codigo == "":
            print("El codigo no puede estar vacio.")
            return
        for p in self.productos:
            if p.codigo == codigo:
                print("Ya existe un producto con ese codigo.")
                return

        nombre = input("Nombre: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacio.")
            return

        precio = input("Precio: ").strip()
        if precio == "" or float(precio) < 0:
            print("Precio invalido.")
            return
        precio = float(precio)

        cantidad = input("Cantidad: ").strip()
        if cantidad == "" or int(cantidad) < 0:
            print("Cantidad invalida.")
            return
        cantidad = int(cantidad)

        categoria = input("Categoria: ").strip()
        if categoria == "":
            print("La categoria no puede estar vacia.")
            return

        self.productos.append(Producto(codigo, nombre, precio, cantidad, categoria))
        print("Producto registrado.")

    def mostrar_productos(self):
        if len(self.productos) == 0:
            print("No hay productos registrados.")
            return
        for p in self.productos:
            print("Codigo:", p.codigo, "| Nombre:", p.nombre, "| Precio:", p.precio, "| Cantidad:", p.cantidad, "| Categoria:", p.categoria)

    def buscar_producto(self):
        print("1. Por codigo")
        print("2. Por nombre")
        opcion = input("Seleccione: ")

        if opcion == "1":
            codigo = input("Codigo: ")
            for p in self.productos:
                if p.codigo == codigo:
                    print("Codigo:", p.codigo, "| Nombre:", p.nombre, "| Precio:", p.precio, "| Cantidad:", p.cantidad, "| Categoria:", p.categoria)
                    return
            print("Producto no encontrado.")

        elif opcion == "2":
            nombre = input("Nombre: ").lower()
            for p in self.productos:
                if nombre in p.nombre.lower():
                    print("Codigo:", p.codigo, "| Nombre:", p.nombre, "| Precio:", p.precio, "| Cantidad:", p.cantidad, "| Categoria:", p.categoria)

    def actualizar_producto(self):
        codigo = input("Codigo del producto a actualizar: ")
        for p in self.productos:
            if p.codigo == codigo:
                nuevo_precio = input("Nuevo precio (enter para omitir): ").strip()
                if nuevo_precio != "":
                    p.precio = float(nuevo_precio)

                nueva_cantidad = input("Nueva cantidad (enter para omitir): ").strip()
                if nueva_cantidad != "":
                    p.cantidad = int(nueva_cantidad)

                nueva_categoria = input("Nueva categoria (enter para omitir): ").strip()
                if nueva_categoria != "":
                    p.categoria = nueva_categoria

                print("Producto actualizado.")
                return
        print("Producto no encontrado.")

    def eliminar_producto(self):
        codigo = input("Codigo del producto a eliminar: ")
        for i in range(len(self.productos)):
            if self.productos[i].codigo == codigo:
                self.productos.pop(i)
                print("Producto eliminado.")
                return
        print("Producto no encontrado.")

    def calcular_total_inventario(self):
        total = 0
        for p in self.productos:
            total += p.precio * p.cantidad
        print("Valor total del inventario:", total)

    def mostrar_agotados(self):
        for p in self.productos:
            if p.cantidad == 0:
                print("Codigo:", p.codigo, "| Nombre:", p.nombre)

    def guardar_archivo(self):
        archivo = open("inventario.txt", "w")
        for p in self.productos:
            archivo.write("Codigo: " + p.codigo + "\n")
            archivo.write("Nombre: " + p.nombre + "\n")
            archivo.write("Precio: " + str(p.precio) + "\n")
            archivo.write("Cantidad: " + str(p.cantidad) + "\n")
            archivo.write("Categoria: " + p.categoria + "\n")
            archivo.write("----------\n")
        archivo.close()
        print("Inventario guardado en inventario.txt")


sistema = SistemaInventario()

while True:
    print("\n--- SISTEMA DE INVENTARIO ---")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Calcular valor total")
    print("7. Mostrar agotados")
    print("8. Guardar en archivo")
    print("0. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        sistema.registrar_producto()
    elif opcion == "2":
        sistema.mostrar_productos()
    elif opcion == "3":
        sistema.buscar_producto()
    elif opcion == "4":
        sistema.actualizar_producto()
    elif opcion == "5":
        sistema.eliminar_producto()
    elif opcion == "6":
        sistema.calcular_total_inventario()
    elif opcion == "7":
        sistema.mostrar_agotados()
    elif opcion == "8":
        sistema.guardar_archivo()
    elif opcion == "0":
        print("Hasta luego.")
        break
    else:
        print("Opcion invalida.")
