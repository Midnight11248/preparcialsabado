# niveles.py

import random

MIN_NIVEL = 10
MAX_NIVEL = 100
NUM_MUESTRAS = 200


def generar_muestras():
    # Lista con 200 muestras
    muestras = [random.uniform(MIN_NIVEL, MAX_NIVEL) for _ in range(NUM_MUESTRAS)]
    return muestras


def calcular_promedio(lista_muestras):
    return sum(lista_muestras) / len(lista_muestras)


def clasificar_nivel(promedio):

    print(f"\n📊 Promedio del nivel: {promedio:.2f} m")

    if promedio < 30:
        print("🚨 NIVEL BAJO - Activar plan de contingencia")

    elif promedio > 80:
        print("⚠️ NIVEL ALTO - Abrir compuertas")

    else:
        print("✅ NIVEL NORMAL - Operación estable")