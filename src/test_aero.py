import unittest
from aero import calcul


class TestAero(unittest.TestCase):
    def test_arret(self):
        self.assertEqual(calcul(0), (0, 0))

    def test_conversion(self):
        self.assertEqual(calcul(36), (36, 0.36))

    def test_doublement(self):
        f, p = calcul(50)
        f2, p2 = calcul(100)
        self.assertAlmostEqual(f2, 4 * f)
        self.assertAlmostEqual(p2, 8 * p)

    def test_cx(self):
        self.assertAlmostEqual(calcul(90, cx=0.24)[0], 180)

    def test_erreurs(self):
        for valeurs in [(-1,), (float("nan"),), (float("inf"),), (90, 0),
                        (90, 1.2, -1), (90, 1.2, 0.3, 0), (1e300,)]:
            with self.subTest(valeurs=valeurs):
                with self.assertRaises(ValueError):
                    calcul(*valeurs)


if __name__ == "__main__":
    unittest.main()
