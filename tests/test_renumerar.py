"""Pruebas de la herramienta de renumeración: inserción de clases y de bloques."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import renumerar as R  # noqa: E402

BM = {n: n + 1 for n in range(23, 51)}  # se inserta un bloque en la posición 23


class Bloques(unittest.TestCase):
    def test_citas(self):
        casos = {
            "la parte 23, donde": "la parte 24, donde",
            "De la parte 26.": "De la parte 27.",
            "partes 22–27": "partes 22–28",
            "bloques 25, 26 y 27": "bloques 26, 27 y 28",
            "Partes 01–06": "Partes 01–06",
            "clase 23.05": "clase 23.05",  # los códigos de clase los trata reescribir()
            "en 2026 hubo 23 concursos": "en 2026 hubo 23 concursos",
        }
        for antes, despues in casos.items():
            self.assertEqual(R.desplazar_bloques(antes, BM), despues, antes)

    def test_enlaces(self):
        antes = "[23 · Autopublicación](../partes/23-autopublicacion.md) y [g](glosarios/bloque-50.md)"
        self.assertEqual(R.desplazar_bloques(antes, BM),
                         "[24 · Autopublicación](../partes/24-autopublicacion.md) y [g](glosarios/bloque-51.md)")

    def test_codigos_de_clase(self):
        nuevo = {"23.01": (24, 1), "22.01": (22, 1)}
        self.assertEqual(R.reescribir("clase 23.01 y [a](classes/23/01/README.md)", nuevo),
                         "clase 24.01 y [a](classes/24/01/README.md)")


class Curriculo(unittest.TestCase):
    def test_titulos_unicos_y_destinos_sin_colision(self):
        destinos = list(R.nueva_numeracion().values())
        self.assertEqual(len(destinos), len(set(destinos)))


if __name__ == "__main__":
    unittest.main()
