# UNAD - Lenguajes Interpretados (202037696)
# Tarea 2: Control de voltaje del banco de baterías 24 V (sensor INA219)

"""Simulación del control de voltaje de un banco de baterías de 24 V."""

VOLTAJE_CORTE = 30.0        # Sobretensión extrema (V)
VOLTAJE_DESCARGA = 21.0     # Descarga profunda (V)
VOLTAJE_FLOTACION = 27.5    # Límite superior de flotación (V)


def ejecutar_simulacion_baterias():
    """Ejecuta el monitoreo del banco con un número máximo de lecturas."""
    chequeo_baterias = True
    lectura = 0

    voltios = float(input("Ingrese el voltaje inicial del banco: "))
    max_lecturas = float(input("\nIngrese el máximo de lecturas: "))

    while chequeo_baterias and lectura < max_lecturas:
        lectura += 1
        print("Lectura", lectura, "- Voltaje:", round(voltios, 1), "V")
        if voltios > VOLTAJE_CORTE:
            print("PELIGRO: Sobretensión extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < VOLTAJE_DESCARGA:
            print("Protección: Desconexión de carga por descarga")
            voltios += 1.0
        elif VOLTAJE_DESCARGA <= voltios <= VOLTAJE_FLOTACION:
            print("Protección: Sistema operativo en flotación")
            voltios += 0.2
        else:
            print("Protección: Disipador térmico activado")
            voltios -= 1.5

    print("Monitoreo finalizado.")


if __name__ == "__main__":
    ejecutar_simulacion_baterias()