import unittest
from fonctionsTemporelles import FonctionsTemporelles as temporelles

class FonctionsTemporelleTest(unittest.TestCase):
    def test_creer_date(self):
        self.assertEqual(temporelles.creer_date(2025, 12, 31).strip(), "2025-12-31")
        self.assertEqual(temporelles.creer_date(2025, 1, 1).strip(), "2025-01-01")

    def test_decrire_moment(self):
        self.assertEqual(temporelles.decrire_moment(5).lower(), "nuit")
        self.assertEqual(temporelles.decrire_moment(7).lower(), "avant-midi")
        self.assertEqual(temporelles.decrire_moment(12).lower(), "après-midi")
        self.assertEqual(temporelles.decrire_moment(15).lower(), "après-midi")
        self.assertEqual(temporelles.decrire_moment(18).lower(), "soir")
        self.assertEqual(temporelles.decrire_moment(21).lower(), "soir")
        self.assertEqual(temporelles.decrire_moment(22).lower(), "nuit")
        self.assertEqual(temporelles.decrire_moment(23).lower(), "nuit")

    def test_heure_en_texte(self):
        self.assertEqual(temporelles.heure_en_texte(12, 41).strip(), "12:41")
        self.assertEqual(temporelles.heure_en_texte(23, 59).strip(), "23:59")

    def test_heure_en_texte_2(self):
        self.assertEqual(temporelles.heure_en_texte(23, 0).strip(), "23:00")
        self.assertEqual(temporelles.heure_en_texte(2, 59).strip(), "02:59")
        self.assertEqual(temporelles.heure_en_texte(0, 0).strip(), "00:00")
        self.assertEqual(temporelles.heure_en_texte(2, 5).strip(), "02:05")

    def test_quelle_heure_sera_t_il(self):
        self.assertEqual(temporelles.quelle_heure_sera_t_il(12, 41, 1, 30).strip(), "14:11")

    def test_quelle_heure_sera_t_il_2(self):
        self.assertEqual(temporelles.quelle_heure_sera_t_il(12, 41, 1, 30).strip(), "14:11")
        self.assertEqual(temporelles.quelle_heure_sera_t_il(23, 59, 0, 1).strip(), "00:00")

    def test_quelle_heure_sera_t_i_3(self):
        self.assertEqual(temporelles.quelle_heure_sera_t_il(12, 41, 1, 20).strip(), "14:01")
        self.assertEqual(temporelles.quelle_heure_sera_t_il(23, 59, 0, 1).strip(), "00:00")