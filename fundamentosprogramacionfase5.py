# Problema 5: Una matriz registra las horas trabajadas por un equipo
# Curso: Fundamentos de Programación - UNAD
# Fase 5 - Evaluación Final POA

# --------------------------
# Módulo / Función requerida
# --------------------------
def calcular_y_clasificar(matriz_recursos):
    """
    Función que recibe la matriz, calcula el total de horas semanales
    y clasifica la jornada: Sobretiempo (>40h) o Horario Estándar (<=40h)
    """
    resultados = []
    UMBRAL = 40  # Límite de horas estándar

    # Recorremos cada recurso en la matriz
    for recurso in matriz_recursos:
        nombre = recurso[0]               # Extrae el nombre
        horas_dias = recurso[1:]          # Extrae horas de lunes a viernes
        total = sum(horas_dias)           # Suma todas las horas

        # Clasificación según regla de negocio
        if total > UMBRAL:
            tipo_jornada = "Sobretiempo"
        else:
            tipo_jornada = "Horario Estándar"

        # Guardamos resultado
        resultados.append([nombre, total, tipo_jornada])

    return resultados


# --------------------------
# Datos: Matriz de 4 recursos
# Estructura: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
# --------------------------
matriz_horas = [
    ["Ana", 8, 9, 8, 10, 8],
    ["Carlos", 7, 8, 7, 8, 7],
    ["Luisa", 9, 9, 9, 9, 9],
    ["Javier", 8, 8, 8, 8, 7]
]


# --------------------------
# Ejecución y Salida
# --------------------------
if __name__ == "__main__":
    print("=== REPORTE DE HORAS TRABAJADAS ===\n")

    # Llamamos a la función
    reporte = calcular_y_clasificar(matriz_horas)

    # Mostramos resultados
    for dato in reporte:
        nombre, total, clasificacion = dato
        print(f"Recurso: {nombre}")
        print(f"Total horas semanales: {total} h")
        print(f"Clasificación: {clasificacion}\n")
