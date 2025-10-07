import unittest
from fonctionsMathematiques import FonctionsMathematiques as math

class FonctionsMathematiquesTest(unittest.TestCase):
    def test_est_divisible(self):
        self.assertTrue(math.est_divisible(1, 1))
        self.assertTrue(math.est_divisible(5, 1))
        self.assertTrue(math.est_divisible(221, 13))
        self.assertFalse(math.est_divisible(221, 0))
        self.assertFalse(math.est_divisible(221, 4))
        self.assertFalse(math.est_divisible(13, 221))

    def test_est_pair(self):
        self.assertTrue(math.est_pair(2))
        self.assertTrue(math.est_pair(4834756))
        self.assertFalse(math.est_pair(1))
        self.assertFalse(math.est_pair(22109191))

    def test_est_impair(self):
        self.assertFalse(math.est_impair(2))
        self.assertFalse(math.est_impair(4834756))
        self.assertTrue(math.est_impair(1))
        self.assertTrue(math.est_impair(22109191))

    def test_est_positif(self):
        self.assertTrue(math.est_positif(2))
        self.assertTrue(math.est_positif(4834756))
        self.assertFalse(math.est_positif(0))
        self.assertFalse(math.est_positif(-928))

    def test_racine_carree(self):
        self.assertEqual(math.racine_carree(4), 2)
        self.assertEqual(math.racine_carree(0), 0)
        self.assertEqual(math.racine_carree(81), 9)

    def test_racine_carree_2(self):
        self.assertEqual(math.racine_carree(8), 2)
        self.assertEqual(math.racine_carree(82), 9)
        self.assertEqual(math.racine_carree(-82), 0)

    def test_valeur_absolue(self):
        self.assertEqual(math.valeur_absolue(2), 2)
        self.assertEqual(math.valeur_absolue(-2), 2)
        self.assertEqual(math.valeur_absolue(0), 0)

    def test_somme_1_a_n(self):
        self.assertEqual(math.somme_1_a_n(2), 3)
        self.assertEqual(math.somme_1_a_n(-2), 0)
        self.assertEqual(math.somme_1_a_n(100), 5050)

    def test_pgcd(self):
        self.assertEqual(math.pgcd(10, 15), 5)
        self.assertEqual(math.pgcd(15, 10), 5)
        self.assertEqual(math.pgcd(31, 7), 1)
        self.assertEqual(math.pgcd(7, 31), 1)

    def test_pgcd_2(self):
        self.test_pgcd()  # Réutilise les mêmes cas

    def test_ppcm(self):
        self.assertEqual(math.ppcm(10, 15), 30)
        self.assertEqual(math.ppcm(15, 10), 30)
        self.assertEqual(math.ppcm(3, 7), 21)
        self.assertEqual(math.ppcm(7, 3), 21)

    def test_ppcm2(self):
        self.test_ppcm()  # Réutilise les mêmes cas

    def test_syracuse(self):
        self.assertEqual(math.syracuse(6), 8)

    def test_syracuse_2(self):
        self.assertEqual(math.syracuse(0), -1)
        self.assertEqual(math.syracuse(1), 0)

    def test_syracuse_3(self):
        self.assertEqual(math.syracuse(15), 17)

    def test_fizzbuzz(self):
        dixSept = "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz 16 17"
        self.assertEqual(math.fizzbuzz(17).lower().strip(), dixSept.lower().strip())
        self.assertEqual(math.fizzbuzz(0).lower().strip(), "")

    def test_fizzbuzz_2(self):
        vingt = "1 2 Fizz 4 Buzz Fizz 7 8 Fizz Buzz 11 Fizz 13 14 FizzBuzz 16 17 Fizz 19 Buzz"
        self.assertEqual(math.fizzbuzz(20).lower().strip(), vingt.lower().strip())

    def test_table_de_multiplication(self):
        table5 = "5 x 1 = 5\n5 x 2 = 10\n5 x 3 = 15\n5 x 4 = 20\n5 x 5 = 25\n5 x 6 = 30\n5 x 7 = 35\n5 x 8 = 40\n5 x 9 = 45\n5 x 10 = 50\n5 x 11 = 55\n5 x 12 = 60"
        self.assertEqual(math.table_de_multiplication(5).strip(), table5.strip())
        table1 = "1 x 1 = 1\n1 x 2 = 2\n1 x 3 = 3\n1 x 4 = 4\n1 x 5 = 5\n1 x 6 = 6\n1 x 7 = 7\n1 x 8 = 8\n1 x 9 = 9\n1 x 10 = 10\n1 x 11 = 11\n1 x 12 = 12"
        self.assertEqual(math.table_de_multiplication(1).strip(), table1.strip())

    def test_table_de_multiplication_2(self):
        tablem5 = "-5 x 1 = -5\n-5 x 2 = -10\n-5 x 3 = -15\n-5 x 4 = -20\n-5 x 5 = -25\n-5 x 6 = -30\n-5 x 7 = -35\n-5 x 8 = -40\n-5 x 9 = -45\n-5 x 10 = -50\n-5 x 11 = -55\n-5 x 12 = -60"
        self.assertEqual(math.table_de_multiplication(-5).strip(), tablem5.strip())
        table0 = "0 x 1 = 0\n0 x 2 = 0\n0 x 3 = 0\n0 x 4 = 0\n0 x 5 = 0\n0 x 6 = 0\n0 x 7 = 0\n0 x 8 = 0\n0 x 9 = 0\n0 x 10 = 0\n0 x 11 = 0\n0 x 12 = 0"
        self.assertEqual(math.table_de_multiplication(0).strip(), table0.strip())

    def test_moyenne_de_deux_nombres(self):
        self.assertEqual(math.moyenne_de_deux_nombres(1, 2), 1.5)
        self.assertEqual(math.moyenne_de_deux_nombres(-1.5, 2.5), 0.5)

    def test_moyenne_de_deux_nombres_entiers(self):
        self.assertEqual(math.moyenne_de_deux_nombres_entiers(1, 3), 2)
        self.assertEqual(math.moyenne_de_deux_nombres_entiers(1, 2), 1.5)

    def test_plus_grand_de_trois_nombres(self):
        self.assertEqual(math.plus_grand_de_trois_nombres(1, 2, 3), 3)
        self.assertEqual(math.plus_grand_de_trois_nombres(1, 3, 2), 3)
        self.assertEqual(math.plus_grand_de_trois_nombres(2, 1, 3), 3)
        self.assertEqual(math.plus_grand_de_trois_nombres(2, 3, 1), 3)
        self.assertEqual(math.plus_grand_de_trois_nombres(3, 1, 2), 3)
        self.assertEqual(math.plus_grand_de_trois_nombres(3, 2, 1), 3)

    def test_plus_grand_de_trois_nombres_2(self):
        self.assertEqual(math.plus_grand_de_trois_nombres(1, 1, 2), 2)
        self.assertEqual(math.plus_grand_de_trois_nombres(1, 2, 1), 2)
        self.assertEqual(math.plus_grand_de_trois_nombres(2, 1, 1), 2)
        self.assertEqual(math.plus_grand_de_trois_nombres(1, 2, 2), 2)
        self.assertEqual(math.plus_grand_de_trois_nombres(2, 1, 2), 2)
        self.assertEqual(math.plus_grand_de_trois_nombres(2, 2, 1), 2)
        self.assertEqual(math.plus_grand_de_trois_nombres(1, 1, 1), 1)

    def test_est_strictement_entre(self):
        self.assertTrue(math.est_strictement_entre(2, 1, 3))
        self.assertTrue(math.est_strictement_entre(2, 3, 1))
        self.assertFalse(math.est_strictement_entre(2, 3, 2))
        self.assertFalse(math.est_strictement_entre(3, 3, 1))
        self.assertFalse(math.est_strictement_entre(5, 3, 1))
        self.assertFalse(math.est_strictement_entre(5, 1, 3))

    def test_factorielle(self):
        self.assertEqual(math.factorielle(3), 6)
        self.assertEqual(math.factorielle(6), 720)
        self.assertEqual(math.factorielle(-4), 0)
        self.assertEqual(math.factorielle(0), 1)
        self.assertEqual(math.factorielle(1), 1)

    def test_factorielle_2(self):
        self.assertEqual(math.factorielle(13), 6227020800)