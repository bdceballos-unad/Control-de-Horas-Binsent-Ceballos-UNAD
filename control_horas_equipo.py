"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema: Matriz de horas trabajadas semanales y clasificación de jornada laboral
"""


def solicitar_horas_dia(dia, nombre_recurso):
    """Solicita y valida que las horas ingresadas para un día sean numéricas (0 a 24)."""
    while True:
        try:
            horas = float(input(f"  Ingrese horas del {dia} para {nombre_recurso}: "))
            if 0 <= horas <= 24:
                return horas
            print("  [Error] Ingrese un valor coherente entre 0 y 24 horas.")
        except ValueError:
            print("  [Error] Entrada inválida. Debe ingresar un valor numérico.")


def crear_matriz_recursos(cantidad_recursos=4):
    """
    Crea una matriz con 4 recursos con el formato:
    [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
    """
    matriz = []
    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"]

    print("=== REGISTRO DE HORAS SEMANALES DEL EQUIPO ===")
    for i in range(cantidad_recursos):
        print(f"\n--- Recurso #{i + 1} ---")
        while True:
            nombre = input("Nombre del recurso: ").strip()
            if nombre:
                break
            print("  [Error] El nombre no puede estar vacío.")

        fila_recurso = [nombre]
        for dia in dias_semana:
            horas = solicitar_horas_dia(dia, nombre)
            fila_recurso.append(horas)

        matriz.append(fila_recurso)

    return matriz


def evaluar_jornada_recurso(fila_recurso):
    """
    Función modular requerida:
    - Calcula la suma total de horas semanales por recurso.
    - Clasifica la jornada laboral (> 40: 'Sobretiempo', <= 40: 'Horario estándar').
    """
    total_horas = 0.0
    for indice in range(1, 6):
        total_horas += fila_recurso[indice]

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_resultados(matriz):
    """Muestra el nombre de cada recurso, total de horas semanales y clasificación."""
    print("\n" + "=" * 68)
    print("                 REPORTE SEMANAL DE JORNADA LABORAL")
    print("=" * 68)
    print(f"{'Nombre del Recurso':<25} | {'Total Horas':<15} | {'Clasificación':<20}")
    print("-" * 68)

    for fila in matriz:
        nombre = fila[0]
        total_semanal, clasificacion = evaluar_jornada_recurso(fila)
        print(f"{nombre:<25} | {total_semanal:<15g} | {clasificacion:<20}")

    print("=" * 68)


def main():
    CANTIDAD_RECURSOS = 4
    matriz_equipo = crear_matriz_recursos(CANTIDAD_RECURSOS)
    mostrar_resultados(matriz_equipo)


if __name__ == "__main__":
    main()
