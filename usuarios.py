# usuarios.py

ingenieros = {}   # {usuario: {id, nombre, contraseña}}


def registrar_ingeniero():
    id_ingeniero = input("ID: ")
    nombre = input("Nombre: ")
    usuario = input("Usuario: ")
    contraseña = input("Contraseña: ")

    if usuario in ingenieros:
        print("⚠️ Usuario ya existe.")
    else:
        ingenieros[usuario] = {
            "id": id_ingeniero,
            "nombre": nombre,
            "contraseña": contraseña
        }
        print("✅ Ingeniero registrado correctamente.")


def obtener_usuarios():
    return ingenieros