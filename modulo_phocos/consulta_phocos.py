# UNAD - Lenguajes Interpretados (202037696)
# Tarea 3 - Paso 4: Consulta segura del controlador Phocos MPPT

"""Consulta segura del mapa de registros del controlador Phocos MPPT."""

MAX_INTENTOS = 5  # Control numérico: máximo de consultas

mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}


def buscar_registro(entrada):
    """Busca un registro por dirección hexadecimal o por nombre de fuente."""
    registro = mppt_phocos.get(entrada.lower())
    if registro is None:
        for direccion in mppt_phocos:
            datos = mppt_phocos.get(direccion)
            if datos.get("hardware_source") == entrada.upper():
                registro = datos
    return registro


def ejecutar_consulta_interactiva():
    """Ejecuta el ciclo de consultas con un número máximo de intentos."""
    print("CONSULTA DE REGISTROS - PHOCOS MPPT")
    print("Registros disponibles:")
    for direccion in mppt_phocos:
        fuente = mppt_phocos.get(direccion).get("hardware_source")
        print(direccion, "->", fuente)
    print("Escriba una dirección (ej: 0x10) o una fuente (ej: BATTERY).")
    print("Escriba 'salir' para terminar.\n")

    for intento in range(1, MAX_INTENTOS + 1):
        entrada = input(f"Consulta {intento} de {MAX_INTENTOS}: ").strip()
        if entrada.lower() == "salir":
            print("Programa finalizado.")
            break

        registro = buscar_registro(entrada)
        if registro is None:
            print("Error: el registro", entrada, "no existe.\n")
        else:
            print("Fuente:", registro.get("hardware_source"))
            print("Valor máximo seguro:", registro.get("max_safe_value"))
            print("Bandera del sistema:", registro.get("system_flag"), "\n")

        if intento == MAX_INTENTOS:
            print("Se alcanzó el límite de consultas.")


if __name__ == "__main__":
    ejecutar_consulta_interactiva()