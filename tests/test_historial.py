import json
import tempfile
import unittest
from pathlib import Path

from backend.historial import Historial, HistorialError


class PruebasHistorial(unittest.TestCase):
    def setUp(self):
        self.carpeta = tempfile.TemporaryDirectory()
        self.ruta = Path(self.carpeta.name) / "datos" / "historial.json"
        self.historial = Historial(self.ruta)

    def tearDown(self):
        self.carpeta.cleanup()

    def test_sin_archivo_empieza_vacio(self):
        self.assertEqual(self.historial.cargar(), [])

    def test_guardar_crea_la_carpeta_y_numera_desde_1(self):
        self.assertEqual(self.historial.guardar_partida("Luna", 7, 70), 1)
        self.assertEqual(self.historial.guardar_partida("Luna", 5, 50), 2)
        self.assertEqual(len(self.historial.cargar()), 2)

    def test_conserva_los_datos_al_reiniciar(self):
        self.historial.guardar_partida("Luna", 7, 70)
        registro = Historial(self.ruta).cargar()[0]
        self.assertEqual(registro, {"partida": 1, "alias": "Luna", "aciertos": 7, "puntaje": 70})

    def test_consecutivo_continua_tras_reiniciar(self):
        self.historial.guardar_partida("Luna", 7, 70)
        self.assertEqual(Historial(self.ruta).guardar_partida("Sol", 3, 30), 2)

    def test_consecutivo_usa_el_mayor_numero_guardado(self):
        self.ruta.parent.mkdir(parents=True)
        self.ruta.write_text(json.dumps([
            {"partida": 2, "alias": "Luna", "aciertos": 7, "puntaje": 70},
            {"partida": 5, "alias": "Sol", "aciertos": 3, "puntaje": 30},
        ]), encoding="utf-8")
        self.assertEqual(self.historial.guardar_partida("Mar", 4, 40), 6)

    def test_archivo_ilegible_no_se_sobrescribe(self):
        self.ruta.parent.mkdir(parents=True)
        self.ruta.write_text("{esto no es json", encoding="utf-8")
        with self.assertRaises(HistorialError):
            self.historial.guardar_partida("Luna", 7, 70)
        self.assertEqual(self.ruta.read_text(encoding="utf-8"), "{esto no es json")

    def test_formato_invalido_lanza_error(self):
        self.ruta.parent.mkdir(parents=True)
        self.ruta.write_text(json.dumps(["no", "son", "registros"]), encoding="utf-8")
        with self.assertRaises(HistorialError):
            self.historial.cargar()


if __name__ == "__main__":
    unittest.main()
