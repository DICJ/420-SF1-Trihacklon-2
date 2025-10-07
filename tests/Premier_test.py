import unittest
from fonctionsMathematiques import FonctionsMathematiques as maths

class PremierTest(unittest.TestCase): 
    def test_est_premier_simple(self):
        self.assertTrue(maths.est_premier(23))
        self.assertFalse(maths.est_premier(12))
    
    def test_est_premier_limite(self):
        self.assertFalse(maths.est_premier(1))
        self.assertTrue(maths.est_premier(2))
    
    def test_est_premier_gros(self):
        self.assertTrue(maths.est_premier(278_786_533))
        self.assertFalse(maths.est_premier(27_109 * 15_199))
        
    def test_est_premier_moyen(self):
        self.assertTrue(maths.est_premier(781_967_633))
        self.assertFalse(maths.est_premier(2_579_609))
    
    def test_est_premier_gros_encore(self):
        self.assertTrue(maths.est_premier(336_954_173))
        self.assertFalse(maths.est_premier(9_643 * 18_353))
    
    def test_est_premier_sophie_germain(self):
        self.assertTrue(maths.est_premier_sophie_germain(82_223))
        self.assertFalse(maths.est_premier_sophie_germain(4_837_492))
        self.assertFalse(maths.est_premier_sophie_germain(689_141))
    
    def test_est_premier_sophie_germain_petit(self):    
        self.assertTrue(maths.est_premier_sophie_germain(5))
        self.assertFalse(maths.est_premier_sophie_germain(7))
        self.assertTrue(maths.est_premier_sophie_germain(11))
    
    def test_est_premier_sur(self):
        self.assertTrue(maths.est_premier_sur(164_447))
        self.assertFalse(maths.est_premier_sur(689_141))
    
    def test_est_premier_sur_petit(self):
        self.assertTrue(maths.est_premier_sur(5))
        self.assertFalse(maths.est_premier_sur(29))
        self.assertTrue(maths.est_premier_sur(7))
    
    def test_est_premier_jumeau(self):    
        self.assertFalse(maths.est_jumeau(23))
        self.assertFalse(maths.est_jumeau(12))
        self.assertTrue(maths.est_jumeau(29))
        self.assertTrue(maths.est_jumeau(31))
    
    def test_est_premier_jumeau_large(self):
        self.assertTrue(maths.est_jumeau(557_519))
        self.assertTrue(maths.est_jumeau(557_521))
        self.assertTrue(maths.est_jumeau(27_941)) 
        self.assertFalse(maths.est_jumeau(28_069))

    def test_est_semi_premier_simple(self):
        self.assertTrue(maths.est_semi_premier(22))
        self.assertFalse(maths.est_semi_premier(12))
    
    def test_est_semi_premier_simple_encore(self):
        self.assertFalse(maths.est_semi_premier(23))
        self.assertFalse(maths.est_semi_premier(29 * 23 * 11))
        self.assertTrue(maths.est_semi_premier(29 * 23))
    
    def test_est_semi_premier_limite(self):
        self.assertFalse(maths.est_semi_premier(1))
        self.assertFalse(maths.est_semi_premier(2))
        self.assertFalse(maths.est_semi_premier(3))
        self.assertTrue(maths.est_semi_premier(4))
    
    def test_est_semi_premier_simple_large(self):
        self.assertTrue(maths.est_semi_premier(29_077 * 15_161))
        self.assertFalse(maths.est_semi_premier(3_533 * 691 * 607))
    
    def test_est_semi_premier_simple_encore_large(self):
        self.assertFalse(maths.est_semi_premier(1_362_941_563))
        self.assertTrue(maths.est_semi_premier(8_069 * 26_119))
    
    def test_est_semi_premier_outputs(self):
        reponses = maths.est_semi_premier_avec_facteurs(22)
        self.assertTrue(reponses[0])
        self.assertTrue(reponses[1]== 11 or reponses[2]== 11)
        self.assertTrue(reponses[1]== 2 or reponses[2]== 2)

    def test_est_semi_premier_output_large(self):
        reponses = maths.est_semi_premier_avec_facteurs(27_109 * 15_199)
        self.assertTrue(reponses[0])
        self.assertTrue(reponses[1]== 27_109 or reponses[2]== 27_109)
        self.assertTrue(reponses[1]== 15_199 or reponses[2]== 15_199)
    
        reponses = maths.est_semi_premier_avec_facteurs(39989 * 39989)
        self.assertTrue(reponses[0])
        self.assertTrue(reponses[1] == 39989)
        self.assertTrue(reponses[2] == 39989) 
                        
        self.assertFalse(maths.est_semi_premier_avec_facteurs(2_803 * 317 * 883)[0])
        self.assertFalse(maths.est_semi_premier_avec_facteurs(313_675_393)[0])
    
    def test_est_semi_premier_output_petit_pareil(self):
        reponses = maths.est_semi_premier_avec_facteurs(29 * 23)
        self.assertTrue(reponses[0])
        self.assertTrue(reponses[1] == 29 or reponses[2] == 29)
        self.assertTrue(reponses[1] == 23 or reponses[2] == 23)

        reponses = maths.est_semi_premier_avec_facteurs(2 * 2)
        self.assertTrue(reponses[0])
        self.assertEqual(reponses[1], 2)
        self.assertEqual(reponses[2], 2)