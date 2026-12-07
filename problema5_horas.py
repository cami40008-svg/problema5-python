# Problema 5: Total de horas semanales y clasificación de jornada laboral

# Matriz con recursos : [ Nombre, Lunes, Martes, Miércoles, Jueves, Viernes ]
horas_equipo =[
    ["Camila", 8, 8, 8, 8, 8],    # Total: 40 horas - Horario Estandar
    ["Mateo", 9, 9, 8, 9, 8],      # Total: 43 horas - Horario Extendido
    ["Sofia", 7, 8, 8,7, 6],       # Total: 36 horas - Horario Reducido
    ["Isabella", 10, 8, 9,8,7]    # Total: 42 horas - Horario Estandar

]

def evaluar_jornada(recurso):
    """Calcula el total de horas semanales y clasifica la jornada. """
    nombre= recurso[0]
    horas_semana = recurso [1:] #Toma Lunes a Viernes
    total_horas = 0
    for hora in horas_semana:
        total_horas += hora

    if total_horas> 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"
    return nombre, total_horas, clasificacion 

def mostrar_reporte (matriz_recurso): 
    """ Recorre la matriz y muestra el reporte de cada recurso."""
    print("=== REPORTE SEMANAL DE HORAS TRABAJADAS ===")
    for recurso in matriz_recurso:
        nombre, total_horas, clasificacion =evaluar_jornada(recurso)
        print(
            f"Recurso:{nombre} | "
            f"Total de horas: {total_horas} | "
            f"Clasificación: {clasificacion}"

        )

        # Ejecucion principal del programa
        mostrar_reporte(horas_equipo)    