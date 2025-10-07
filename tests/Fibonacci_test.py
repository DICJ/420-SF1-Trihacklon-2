import unittest
from fonctionsMathematiques import FonctionsMathematiques as maths

class FibonnaciTest(unittest.TestCase):
    
    def test_est_dans_fibo(self):
        self.assertTrue(maths.est_dans_fibonacci(2))
        self.assertFalse(maths.est_dans_fibonacci(4))
    
    def test_est_dans_fibo_moyen(self):
        self.assertTrue(maths.est_dans_fibonacci(317_811))
        self.assertFalse(maths.est_dans_fibonacci(417_811))

    def test_est_dans_fibo_large(self):
        self.assertTrue(maths.est_dans_fibonacci(701_408_733))
        self.assertFalse(maths.est_dans_fibonacci(701_408_734))

    def test_est_dans_fibo_position(self):
        _, position = maths.est_dans_fibonacci_avec_position(2)
        self.assertEqual(3, position)
    
    def test_est_dans_fibo_moyen_position(self):
        _, position = maths.est_dans_fibonacci_avec_position(317_811)
        self.assertEqual(28, position)
    
    def test_est_dans_fibo_large_position(self):
        _, position = maths.est_dans_fibonacci_avec_position(701_408_733)
        self.assertEqual(44, position)
