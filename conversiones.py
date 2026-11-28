"""
Módulo de conversiones de unidades de medida.
Incluye conversiones de longitud, volumen, masa, temperatura y velocidad.
"""


# =====================================================
# 3.1  Centímetros <-> Pulgadas
# =====================================================
def cm_a_pulgadas(cm: float) -> float:
    """Convierte centímetros a pulgadas (1 pulgada = 2.54 cm exactos)."""
    return cm / 2.54


def pulgadas_a_cm(pulgadas: float) -> float:
    """Convierte pulgadas a centímetros."""
    return pulgadas * 2.54


# =====================================================
# 3.2  Pies <-> Metros
# =====================================================
def pies_a_metros(pies: float) -> float:
    """Convierte pies a metros (1 pie = 0.3048 m exactos)."""
    return pies * 0.3048


def metros_a_pies(metros: float) -> float:
    """Convierte metros a pies."""
    return metros / 0.3048


# =====================================================
# 3.3  Millas <-> Kilómetros
# =====================================================
def millas_a_km(millas: float) -> float:
    """Convierte millas a kilómetros (1 milla = 1.609344 km)."""
    return millas * 1.609344


def km_a_millas(km: float) -> float:
    """Convierte kilómetros a millas."""
    return km / 1.609344


# =====================================================
# 3.4  Galones <-> Litros  (galón US líquido)
# =====================================================
def galones_a_litros(galones: float) -> float:
    """Convierte galones (US) a litros (1 gal = 3.785411784 L)."""
    return galones * 3.785411784


def litros_a_galones(litros: float) -> float:
    """Convierte litros a galones (US)."""
    return litros / 3.785411784


# =====================================================
# 3.5  Libras <-> Kilogramos
# =====================================================
def libras_a_kg(libras: float) -> float:
    """Convierte libras a kilogramos (1 lb = 0.45359237 kg)."""
    return libras * 0.45359237


def kg_a_libras(kg: float) -> float:
    """Convierte kilogramos a libras."""
    return kg / 0.45359237


# =====================================================
# EXTRA 1:  Grados Celsius <-> Grados Fahrenheit
# =====================================================
def celsius_a_fahrenheit(c: float) -> float:
    """Convierte grados Celsius a Fahrenheit."""
    return (c * 9 / 5) + 32


def fahrenheit_a_celsius(f: float) -> float:
    """Convierte grados Fahrenheit a Celsius."""
    return (f - 32) * 5 / 9


# =====================================================
# EXTRA 2:  km/h <-> m/s
# =====================================================
def kmh_a_ms(kmh: float) -> float:
    """Convierte kilómetros por hora a metros por segundo."""
    return kmh / 3.6


def ms_a_kmh(ms: float) -> float:
    """Convierte metros por segundo a kilómetros por hora."""
    return ms * 3.6


# =====================================================
# Menú interactivo (solo si se ejecuta como script)
# =====================================================
if __name__ == "__main__":
    print("=== Conversor de Medidas ===")
    print("1) cm <-> pulgadas")
    print("2) pies <-> metros")
    print("3) millas <-> km")
    print("4) galones <-> litros")
    print("5) libras <-> kg")
    print("6) Celsius <-> Fahrenheit")
    print("7) km/h <-> m/s")

    opcion = input("Elige una opción: ")
    valor = float(input("Valor a convertir: "))

    funciones = {
        "1": (cm_a_pulgadas, "cm", "pulgadas"),
        "2": (pies_a_metros, "pies", "metros"),
        "3": (millas_a_km, "millas", "km"),
        "4": (galones_a_litros, "galones", "litros"),
        "5": (libras_a_kg, "libras", "kg"),
        "6": (celsius_a_fahrenheit, "°C", "°F"),
        "7": (kmh_a_ms, "km/h", "m/s"),
    }

    if opcion in funciones:
        fn, u1, u2 = funciones[opcion]
        print(f"{valor} {u1} = {fn(valor):.4f} {u2}")
    else:
        print("Opción no válida.")