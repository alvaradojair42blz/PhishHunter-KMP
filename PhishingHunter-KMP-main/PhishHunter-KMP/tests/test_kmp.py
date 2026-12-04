import unittest

from src.algoritm_kmp import buscar_kmp, construir_tabla_lps


class TestAlgoritmoKMP(unittest.TestCase):
    def test_tabla_lps_clasica(self):
        self.assertEqual(construir_tabla_lps("ababaca"), [0, 0, 1, 2, 3, 0, 1])
        self.assertEqual(construir_tabla_lps("aaaa"), [0, 1, 2, 3])
        self.assertEqual(construir_tabla_lps("abcd"), [0, 0, 0, 0])
        self.assertEqual(construir_tabla_lps(""), [])

    def test_coincidencia_unica_y_multiple(self):
        html = "login-secure form; again login-secure endpoint"
        self.assertEqual(buscar_kmp(html, "login-secure"), [0, 25])

    def test_coincidencias_traslapadas(self):
        self.assertEqual(buscar_kmp("aaaa", "aa"), [0, 1, 2])

    def test_sin_coincidencias_y_casos_borde(self):
        self.assertEqual(buscar_kmp("<html><body>hola</body></html>", "verify-credentials"), [])
        self.assertEqual(buscar_kmp("", "firma"), [])
        self.assertEqual(buscar_kmp("texto", ""), [])
        self.assertEqual(buscar_kmp("abc", "abcdef"), [])


if __name__ == "__main__":
    unittest.main()