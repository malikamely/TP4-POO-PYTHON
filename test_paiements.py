import unittest
from paiements import CarteBancaire, PayPal, Crypto

class TestPaiements(unittest.TestCase):
    
    def test_montant_negatif(self):
        """Vérifie qu'on ne peut pas créer de paiement négatif."""
        with self.assertRaises(ValueError):
            CarteBancaire(-10, "1234567890123456", "123")

    def test_carte_invalide(self):
        """Vérifie la validation de la longueur de la carte."""
        with self.assertRaises(ValueError):
            # Carte trop courte
            CarteBancaire(100, "1234", "000")

    def test_paypal_email(self):
        """Vérifie la validation basique de l'email."""
        with self.assertRaises(ValueError):
            PayPal(50, "email_sans_arobase", "token")

    def test_polymorphisme_message(self):
        """Vérifie que la méthode payer retourne bien la chaîne attendue."""
        c = Crypto(100, "ABCDEF1234567890", "BTC")
        resultat = c.payer()
        self.assertIn("[Crypto]", resultat)
        self.assertIn("BTC", resultat)
        self.assertIn("100.00", resultat)

if __name__ == "__main__":
    unittest.main()