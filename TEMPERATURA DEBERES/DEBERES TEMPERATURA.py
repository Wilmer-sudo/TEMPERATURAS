# Wilmer Ruperto Aucatoma Quishpe
# Función para calcular temperaturas promedio por ciudad

def calcular_promedios(temperaturas):
    """
    Calcula la temperatura promedio para cada ciudad.

    Parámetros:
    temperaturas (dict): Diccionario donde la clave es el nombre de la ciudad
                         y el valor es una lista de temperaturas semanales.

    Retorna:
    dict: Diccionario con la ciudad como clave y su temperatura promedio como valor.
    """
    promedios = {}

    for ciudad, temp_semanas in temperaturas.items():
        # Calcula el promedio sumando todas las temperaturas y dividiendo entre el número de semanas
        promedio = sum(temp_semanas) / len(temp_semanas)
        promedios[ciudad] = promedio

    return promedios


# Ejemplo de uso con 3 ciudades y 4 semanas
datos_temperaturas = {
    "Quito": [15, 16, 14, 15],
    "Guayaquil": [28, 29, 30, 28],
    "Cuenca": [20, 21, 19, 20]
}

# Llamada a la función
promedios_ciudades = calcular_promedios(datos_temperaturas)

# Mostrar resultados
for ciudad, promedio in promedios_ciudades.items():
    print(f"La temperatura promedio en {ciudad} es {promedio:.2f}°C")

# Explicación del código:

#La función calcular_promedios recibe un diccionario con ciudades y sus temperaturas semanales.

#Se recorre cada ciudad y se calcula el promedio usando sum() y len().

#Se retorna un nuevo diccionario con los promedios.

#El ejemplo muestra cómo llamar la función y cómo imprimir los resultados de forma clara.
