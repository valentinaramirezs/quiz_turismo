import unittest

from backend.clasificacion import mejores_partidas


def registro(numero, puntaje, alias="X"):
    return {"partida": numero, "alias": alias, "aciertos": puntaje // 10, "puntaje": puntaje}


class PruebasClasificacion(unittest.TestCase):
    def test_top5_con_empate_gana_la_registrada_antes(self):
        partidas = [registro(1, 50), registro(2, 90), registro(3, 90),
                    registro(4, 20), registro(5, 80), registro(6, 100)]
        top = [(p["puntaje"], p["partida"]) for p in mejores_partidas(partidas)]
        self.assertEqual(top, [(100, 6), (90, 2), (90, 3), (80, 5), (50, 1)])

    def test_con_menos_de_cinco_devuelve_todas(self):
        self.assertEqual(len(mejores_partidas([registro(1, 10), registro(2, 30)])), 2)

    def test_lista_vacia(self):
        self.assertEqual(mejores_partidas([]), [])

    def test_no_modifica_la_lista_original(self):
        partidas = [registro(1, 10), registro(2, 90)]
        mejores_partidas(partidas)
        self.assertEqual([p["partida"] for p in partidas], [1, 2])

    def test_un_alias_puede_aparecer_varias_veces(self):
        partidas = [registro(1, 70, "Luna"), registro(2, 80, "Luna")]
        self.assertEqual([p["partida"] for p in mejores_partidas(partidas)], [2, 1])


if __name__ == "__main__":
    unittest.main()
