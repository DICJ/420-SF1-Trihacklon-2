import unittest
from fonctionsTexte import FonctionsTexte as texte

class FonctionsTexteTest(unittest.TestCase):
    def test_toujours_oui(self):
        self.assertEqual(texte.ToujoursOui().strip(), "Oui")

    def test_creer_nom(self):
        self.assertEqual(texte.CreerNom("Bob", "Boucher").strip(), "Bob Boucher")

    def test_bonjour(self):
        self.assertEqual(texte.Bonjour("fr").strip(), "Bonjour")
        self.assertEqual(texte.Bonjour("en").strip(), "Hello")
        self.assertEqual(texte.Bonjour("es").strip(), "Hola")
        self.assertEqual(texte.Bonjour("patate").strip(), "Bonjour")

    def test_repeter_mot_n_fois(self):
        self.assertEqual(texte.RepeterMotNFois("f", 5).strip(), "f,f,f,f,f")
        self.assertEqual(texte.RepeterMotNFois("f", 0).strip(), "")
        self.assertEqual(texte.RepeterMotNFois("f", 1).strip(), "f")

    def test_creer_phrase(self):
        self.assertEqual(texte.CreerPhrase("Alice", "Blais", 'F', True, 6).strip(),
                         "Alice Blais est droitière. 6,5,4,3,2,1,0.")
        self.assertEqual(texte.CreerPhrase("Bob", "Côté", 'M', False, 1).strip(),
                         "Bob Côté est gaucher. 1,0.")

    def test_creer_phrase_2(self):
        self.assertEqual(texte.CreerPhrase("Alice", "Blais", 'F', True, 6).strip(),
                         "Alice Blais est droitière. 6,5,4,3,2,1,0.")
        self.assertEqual(texte.CreerPhrase("Bob", "Côté", 'M', False, 1).strip(),
                         "Bob Côté est gaucher. 1,0.")
        self.assertEqual(texte.CreerPhrase("Gina", "Lavoie", 'X', True, 3).strip(),
                         "Gina Lavoie est droitier. 3,2,1,0.")