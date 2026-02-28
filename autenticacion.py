# autenticacion.py

def login(usuarios, max_intentos=3):

    for intento in range(1, max_intentos + 1):

        usuario = input("Usuario: ")
        contraseña = input("Contraseña: ")

        if usuario in usuarios and usuarios[usuario]["contraseña"] == contraseña:
            print(f"✅ Bienvenido Ingeniero {usuarios[usuario]['nombre']}")
            return True
        else:
            print(f"❌ Error. Intento {intento} de {max_intentos}")

    print("🔒 Acceso bloqueado.")
    return False