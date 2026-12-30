"""Pruebas del catálogo de premios."""
import argparse
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import premios as P  # noqa: E402


class Catalogo(unittest.TestCase):
    def test_catalogo_valido(self):
        self.assertEqual(P.validar(P.cargar()), [])

    def test_vencidas(self):
        p = {"id": "x", "nombre": "X", "pais": "Chile", "generos": [], "modalidad": "beca", "estado": "convocatoria abierta",
             "ediciones": [{"cierre": "2026-01-31"}]}
        a = argparse.Namespace(pais=None, genero=None, modalidad=None, abiertas=False, vencidas=True, online=False,
                               edad=None, nacionalidad=None)
        self.assertEqual(len(list(P.filtrar([p], a, "2026-02-01"))), 1)
        self.assertEqual(len(list(P.filtrar([p], a, "2026-01-30"))), 0)


if __name__ == "__main__":
    unittest.main()
