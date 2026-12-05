"""
Pruebas unitarias y prueba de escritorio automatizada
Fase 5 - Evaluación Final POA - UNAD (213022)
"""

import unittest
from control_horas_equipo import evaluar_jornada_recurso, mostrar_resultados


class TestControlHorasEquipo(unittest.TestCase):

    def setUp(self):
        # Matriz de prueba con 4 recursos: [Nombre, Lun, Mar, Mié, Jue, Vie]
        self.matriz_prueba = [
            ["Ana Gómez", 8, 9, 8, 9, 8],       # Total: 42 -> Sobretiempo
            ["Carlos Ruiz", 8, 8, 8, 8, 8],     # Total: 40 -> Horario estándar (límite exacto)
            ["Luisa Pérez", 7, 8, 6, 8, 7],     # Total: 36 -> Horario estándar
            ["Mateo Díaz", 9.5, 9, 10, 8, 8.5]  # Total: 45 -> Sobretiempo (con decimales)
        ]

    def test_estructura_matriz_cuatro_recursos(self):
        """Verifica que la matriz tenga 4 recursos y 6 columnas por fila."""
        self.assertEqual(len(self.matriz_prueba), 4)
        for fila in self.matriz_prueba:
            self.assertEqual(len(fila), 6)
            self.assertIsInstance(fila[0], str)

    def test_clasificacion_sobretiempo(self):
        """Verifica que más de 40 horas se clasifique como 'Sobretiempo'."""
        total, clasificacion = evaluar_jornada_recurso(self.matriz_prueba[0])
        self.assertEqual(total, 42)
        self.assertEqual(clasificacion, "Sobretiempo")

    def test_umbral_exacto_40_horas(self):
        """Verifica que exactamente 40 horas NO exceda el umbral ('Horario estándar')."""
        total, clasificacion = evaluar_jornada_recurso(self.matriz_prueba[1])
        self.assertEqual(total, 40)
        self.assertEqual(clasificacion, "Horario estándar")

    def test_menor_a_40_horas(self):
        """Verifica que menos de 40 horas se clasifique como 'Horario estándar'."""
        total, clasificacion = evaluar_jornada_recurso(self.matriz_prueba[2])
        self.assertEqual(total, 36)
        self.assertEqual(clasificacion, "Horario estándar")

    def test_horas_decimales_sobretiempo(self):
        """Verifica suma correcta con valores flotantes."""
        total, clasificacion = evaluar_jornada_recurso(self.matriz_prueba[3])
        self.assertAlmostEqual(total, 45.0)
        self.assertEqual(clasificacion, "Sobretiempo")


if __name__ == "__main__":
    print(">>> Ejecutando visualización de la matriz de prueba:")
    matriz_demo = [
        ["Ana Gómez", 8, 9, 8, 9, 8],
        ["Carlos Ruiz", 8, 8, 8, 8, 8],
        ["Luisa Pérez", 7, 8, 6, 8, 7],
        ["Mateo Díaz", 9, 9, 10, 8, 9]
    ]
    mostrar_resultados(matriz_demo)
    print("\n>>> Ejecutando suite de pruebas unitarias:")
    unittest.main(verbosity=2)
