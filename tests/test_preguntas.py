import json
import tempfile
import unittest
from pathlib import Path

from backend.modelo import Pregunta
from backend.preguntas import cargar_preguntas

BANCO = Path(__file__).resolve().parent.parent / "datos" / "preguntas.json"


class PruebasPreguntas(unittest.TestCase):
    def test_carga_objetos_pregunta_desde_json(self):
        datos = [{"id": 1, "enunciado": "¿?", "opciones": ["A", "B", "C", "D"], "correcta": 2}]
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "p.json"
            ruta.write_text(json.dumps(datos), encoding="utf-8")
            preguntas = cargar_preguntas(ruta)
        self.assertIsInstance(preguntas[0], Pregunta)
        self.assertEqual(preguntas[0].correcta, 2)

    def test_archivo_inexistente_lanza_error(self):
        with self.assertRaises(OSError):
            cargar_preguntas("no_existe.json")

    def test_el_banco_real_tiene_diez_preguntas_validas(self):
        preguntas = cargar_preguntas(BANCO)
        self.assertEqual(len(preguntas), 10)
        self.assertEqual(len({p.id for p in preguntas}), 10)
        self.assertTrue(all(len(p.opciones) == 4 for p in preguntas))


if __name__ == "__main__":
    unittest.main()
