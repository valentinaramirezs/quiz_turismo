import unittest

from backend.alias import validar_alias


class PruebasAlias(unittest.TestCase):
    def test_quita_espacios_de_los_extremos(self):
        self.assertEqual(validar_alias("  Luna "), "Luna")

    def test_rechaza_vacio_o_solo_espacios(self):
        for texto in ("", "   "):
            with self.assertRaises(ValueError):
                validar_alias(texto)

    def test_rechaza_longitud_fuera_de_rango(self):
        for texto in ("a", " b ", "x" * 21):
            with self.assertRaises(ValueError):
                validar_alias(texto)

    def test_acepta_los_limites(self):
        self.assertEqual(validar_alias("ab"), "ab")
        self.assertEqual(validar_alias("x" * 20), "x" * 20)

    def test_conserva_espacios_internos(self):
        self.assertEqual(validar_alias(" Ana Maria "), "Ana Maria")


if __name__ == "__main__":
    unittest.main()
