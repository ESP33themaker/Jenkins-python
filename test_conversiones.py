"""
Tests unitarios para el módulo conversiones.
Se ejecuta con:  python -m unittest test_conversiones.py
"""

import unittest
import conversiones as cv


class TestLongitud(unittest.TestCase):
    """Pruebas para cm/pulgadas, pies/metros y millas/km."""

    def test_cm_a_pulgadas(self):
        # 2.54 cm = 1 pulgada exacta
        self.assertAlmostEqual(cv.cm_a_pulgadas(2.54), 1.0)
        self.assertAlmostEqual(cv.cm_a_pulgadas(0), 0.0)

    def test_pulgadas_a_cm(self):
        self.assertAlmostEqual(cv.pulgadas_a_cm(1), 2.54)

    def test_pies_a_metros(self):
        # 1 pie = 0.3048 m
        self.assertAlmostEqual(cv.pies_a_metros(1), 0.3048)
        self.assertAlmostEqual(cv.pies_a_metros(10), 3.048)

    def test_metros_a_pies(self):
        self.assertAlmostEqual(cv.metros_a_pies(0.3048), 1.0)

    def test_millas_a_km(self):
        self.assertAlmostEqual(cv.millas_a_km(1), 1.609344)
        self.assertAlmostEqual(cv.millas_a_km(0), 0.0)

    def test_km_a_millas(self):
        self.assertAlmostEqual(cv.km_a_millas(1.609344), 1.0)

    def test_ida_y_vuelta_longitud(self):
        """x -> y -> x debe devolver x."""
        valor = 42.5
        self.assertAlmostEqual(cv.pulgadas_a_cm(cv.cm_a_pulgadas(valor)), valor)
        self.assertAlmostEqual(cv.metros_a_pies(cv.pies_a_metros(valor)), valor)
        self.assertAlmostEqual(cv.km_a_millas(cv.millas_a_km(valor)), valor)


class TestVolumen(unittest.TestCase):
    """Pruebas para galones <-> litros."""

    def test_galones_a_litros(self):
        self.assertAlmostEqual(cv.galones_a_litros(1), 3.785411784)

    def test_litros_a_galones(self):
        self.assertAlmostEqual(cv.litros_a_galones(3.785411784), 1.0)

    def test_ida_y_vuelta_volumen(self):
        valor = 7.25
        self.assertAlmostEqual(
            cv.litros_a_galones(cv.galones_a_litros(valor)), valor
        )


class TestMasa(unittest.TestCase):
    """Pruebas para libras <-> kg."""

    def test_libras_a_kg(self):
        self.assertAlmostEqual(cv.libras_a_kg(1), 0.45359237)

    def test_kg_a_libras(self):
        self.assertAlmostEqual(cv.kg_a_libras(0.45359237), 1.0)

    def test_ida_y_vuelta_masa(self):
        valor = 150.0
        self.assertAlmostEqual(cv.kg_a_libras(cv.libras_a_kg(valor)), valor)


class TestTemperatura(unittest.TestCase):
    """Pruebas para Celsius <-> Fahrenheit."""

    def test_puntos_fijos(self):
        # 0°C = 32°F  y  100°C = 212°F
        self.assertAlmostEqual(cv.celsius_a_fahrenheit(0), 32)
        self.assertAlmostEqual(cv.celsius_a_fahrenheit(100), 212)

    def test_fahrenheit_a_celsius(self):
        self.assertAlmostEqual(cv.fahrenheit_a_celsius(32), 0)
        self.assertAlmostEqual(cv.fahrenheit_a_celsius(212), 100)

    def test_ida_y_vuelta_temperatura(self):
        for valor in (-40, 0, 25.5, 100):
            self.assertAlmostEqual(
                cv.fahrenheit_a_celsius(cv.celsius_a_fahrenheit(valor)), valor
            )


class TestVelocidad(unittest.TestCase):
    """Pruebas para km/h <-> m/s."""

    def test_km_h_a_m_s(self):
        # 3.6 km/h = 1 m/s
        self.assertAlmostEqual(cv.kmh_a_ms(3.6), 1.0)
        self.assertAlmostEqual(cv.kmh_a_ms(0), 0.0)

    def test_m_s_a_km_h(self):
        self.assertAlmostEqual(cv.ms_a_kmh(1), 3.6)

    def test_ida_y_vuelta_velocidad(self):
        valor = 120.0
        self.assertAlmostEqual(cv.ms_a_kmh(cv.kmh_a_ms(valor)), valor)


if __name__ == "__main__":
    unittest.main()