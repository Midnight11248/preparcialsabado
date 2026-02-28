# SistemaPresa.py

from usuarios import registrar_ingeniero, obtener_usuarios
from autenticacion import login
from niveles import generar_muestras, calcular_promedio, clasificar_nivel


def main():

    while True:
        print("\n=== SISTEMA DE MONITOREO DE PRESA ===")
        print("1. Registrar Ingeniero")
        print("2. Iniciar Monitoreo")
        print("3. Salir")

        opcion = input("Seleccione opción: ")

        if opcion == "1":
            registrar_ingeniero()

        elif opcion == "2":
            usuarios = obtener_usuarios()

            if not usuarios:
                print("⚠️ No hay ingenieros registrados.")
            else:
                acceso = login(usuarios)

                if acceso:
                    muestras = generar_muestras()
                    promedio = calcular_promedio(muestras)
                    clasificar_nivel(promedio)

        elif opcion == "3":
            print("Sistema finalizado.")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()