class Usuario:
    def __init__(self, documento, nombre, correo, rol, estado):
        self.documento = documento
        self.nombre = nombre
        self.correo = correo
        self.rol = rol
        self.estado = estado


class SistemaUsuarios:
    def __init__(self):
        self.usuarios = []

    def registrar_usuario(self):
        documento = input("Documento: ").strip()
        if documento == "":
            print("El documento no puede estar vacio.")
            return
        for u in self.usuarios:
            if u.documento == documento:
                print("Ya existe un usuario con ese documento.")
                return

        nombre = input("Nombre: ").strip()
        if nombre == "":
            print("El nombre no puede estar vacio.")
            return

        correo = input("Correo: ").strip()
        if correo == "" or "@" not in correo:
            print("Correo invalido.")
            return

        print("Roles: administrador, aprendiz, instructor")
        rol = input("Rol: ").strip().lower()
        if rol not in ["administrador", "aprendiz", "instructor"]:
            print("Rol invalido.")
            return

        self.usuarios.append(Usuario(documento, nombre, correo, rol, "Activo"))
        print("Usuario registrado.")

    def mostrar_usuarios(self):
        if len(self.usuarios) == 0:
            print("No hay usuarios registrados.")
            return
        for u in self.usuarios:
            print("Doc:", u.documento, "| Nombre:", u.nombre, "| Correo:", u.correo, "| Rol:", u.rol, "| Estado:", u.estado)

    def buscar_usuario(self):
        print("1. Por documento")
        print("2. Por correo")
        opcion = input("Seleccione: ")

        if opcion == "1":
            documento = input("Documento: ")
            for u in self.usuarios:
                if u.documento == documento:
                    print("Doc:", u.documento, "| Nombre:", u.nombre, "| Correo:", u.correo, "| Rol:", u.rol, "| Estado:", u.estado)
                    return
            print("Usuario no encontrado.")

        elif opcion == "2":
            correo = input("Correo: ").lower()
            for u in self.usuarios:
                if u.correo.lower() == correo:
                    print("Doc:", u.documento, "| Nombre:", u.nombre, "| Correo:", u.correo, "| Rol:", u.rol, "| Estado:", u.estado)
                    return
            print("Usuario no encontrado.")

    def actualizar_usuario(self):
        documento = input("Documento del usuario a actualizar: ")
        for u in self.usuarios:
            if u.documento == documento:
                nuevo_nombre = input("Nuevo nombre (enter para omitir): ").strip()
                if nuevo_nombre != "":
                    u.nombre = nuevo_nombre

                nuevo_correo = input("Nuevo correo (enter para omitir): ").strip()
                if nuevo_correo != "" and "@" in nuevo_correo:
                    u.correo = nuevo_correo

                nuevo_rol = input("Nuevo rol (enter para omitir): ").strip().lower()
                if nuevo_rol in ["administrador", "aprendiz", "instructor"]:
                    u.rol = nuevo_rol

                nuevo_estado = input("Nuevo estado Activo/Inactivo (enter para omitir): ").strip().capitalize()
                if nuevo_estado in ["Activo", "Inactivo"]:
                    u.estado = nuevo_estado

                print("Usuario actualizado.")
                return
        print("Usuario no encontrado.")

    def eliminar_usuario(self):
        documento = input("Documento del usuario a eliminar: ")
        for i in range(len(self.usuarios)):
            if self.usuarios[i].documento == documento:
                self.usuarios.pop(i)
                print("Usuario eliminado.")
                return
        print("Usuario no encontrado.")

    def mostrar_activos(self):
        for u in self.usuarios:
            if u.estado == "Activo":
                print("Doc:", u.documento, "| Nombre:", u.nombre, "| Rol:", u.rol)

    def contar_roles(self):
        administradores = 0
        aprendices = 0
        instructores = 0
        for u in self.usuarios:
            if u.rol == "administrador":
                administradores += 1
            elif u.rol == "aprendiz":
                aprendices += 1
            elif u.rol == "instructor":
                instructores += 1
        print("Administradores:", administradores)
        print("Aprendices:", aprendices)
        print("Instructores:", instructores)

    def guardar_archivo(self):
        archivo = open("usuarios.txt", "w")
        for u in self.usuarios:
            archivo.write("Documento: " + u.documento + "\n")
            archivo.write("Nombre: " + u.nombre + "\n")
            archivo.write("Correo: " + u.correo + "\n")
            archivo.write("Rol: " + u.rol + "\n")
            archivo.write("Estado: " + u.estado + "\n")
            archivo.write("----------\n")
        archivo.close()
        print("Usuarios guardados en usuarios.txt")


sistema = SistemaUsuarios()

while True:
    print("\n--- SISTEMA DE USUARIOS ---")
    print("1. Registrar usuario")
    print("2. Mostrar usuarios")
    print("3. Buscar usuario")
    print("4. Actualizar usuario")
    print("5. Eliminar usuario")
    print("6. Mostrar activos")
    print("7. Contar por rol")
    print("8. Guardar en archivo")
    print("0. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        sistema.registrar_usuario()
    elif opcion == "2":
        sistema.mostrar_usuarios()
    elif opcion == "3":
        sistema.buscar_usuario()
    elif opcion == "4":
        sistema.actualizar_usuario()
    elif opcion == "5":
        sistema.eliminar_usuario()
    elif opcion == "6":
        sistema.mostrar_activos()
    elif opcion == "7":
        sistema.contar_roles()
    elif opcion == "8":
        sistema.guardar_archivo()
    elif opcion == "0":
        print("Hasta luego.")
        break
    else:
        print("Opcion invalida.")
