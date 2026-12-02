import unittest

from backend.modelo import Partida, Pregunta


def banco(n=10):
    return [Pregunta(i, f"Pregunta {i}", ["A", "B", "C", "D"], 0) for i in range(n)]


class PruebasPregunta(unittest.TestCase):
    def test_exige_cuatro_opciones(self):
        with self.assertRaises(ValueError):
            Pregunta(1, "¿?", ["A", "B", "C"], 0)

    def test_correcta_debe_estar_entre_0_y_3(self):
        for mala in (-1, 4):
            with self.assertRaises(ValueError):
                Pregunta(1, "¿?", ["A", "B", "C", "D"], mala)

    def test_es_correcta(self):
        pregunta = Pregunta(1, "¿?", ["A", "B", "C", "D"], 2)
        self.assertTrue(pregunta.es_correcta(2))
        self.assertFalse(pregunta.es_correcta(0))


class PruebasPartida(unittest.TestCase):
    def test_u1_respuesta_correcta_suma_un_acierto_y_10_puntos(self):
        partida = Partida("Luna", banco())
        self.assertTrue(partida.responder(0))
        self.assertEqual((partida.aciertos, partida.puntaje), (1, 10))

    def test_u2_respuesta_incorrecta_no_suma(self):
        partida = Partida("Luna", banco())
        self.assertFalse(partida.responder(1))
        self.assertEqual((partida.aciertos, partida.errores, partida.puntaje), (0, 1, 0))

    def test_u3_repetir_la_misma_respuesta_cuenta_una_sola_vez(self):
        partida = Partida("Luna", banco())
        partida.responder(0)
        partida.responder(0)
        self.assertEqual((partida.aciertos, partida.puntaje), (1, 10))

    def test_siete_aciertos_y_tres_errores_dan_70(self):
        partida = Partida("Luna", banco())
        for i in range(10):
            partida.responder(0 if i < 7 else 3)
            partida.avanzar()
        self.assertTrue(partida.terminada)
        self.assertEqual((partida.aciertos, partida.errores, partida.puntaje), (7, 3, 70))

    def test_todo_incorrecto_da_cero_y_todo_correcto_da_cien(self):
        for opcion, esperado in ((3, 0), (0, 100)):
            partida = Partida("Luna", banco())
            for _ in range(10):
                partida.responder(opcion)
                partida.avanzar()
            self.assertEqual(partida.puntaje, esperado)

    def test_no_se_avanza_sin_responder(self):
        with self.assertRaises(ValueError):
            Partida("Luna", banco()).avanzar()

    def test_numero_actual_y_total(self):
        partida = Partida("Luna", banco())
        self.assertEqual((partida.numero_actual, partida.total), (1, 10))
        partida.responder(0)
        partida.avanzar()
        self.assertEqual(partida.numero_actual, 2)

    def test_alias_invalido_no_crea_la_partida(self):
        with self.assertRaises(ValueError):
            Partida("   ", banco())

    def test_opcion_fuera_de_rango(self):
        with self.assertRaises(ValueError):
            Partida("Luna", banco()).responder(7)


if __name__ == "__main__":
    unittest.main()
