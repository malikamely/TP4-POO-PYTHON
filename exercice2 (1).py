from abc import ABC, abstractmethod
import math
import unittest

class ColorMixin:
    """
    Classe utilitaire (Mixin) destinée à ajouter une propriété de couleur
    à n'importe quelle autre classe sans interférer avec sa hiérarchie principale.
    """
    def __init__(self, couleur="rouge"):
        self.couleur = couleur

# --- Classe Abstraite
class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        info_couleur = f" ({self.couleur})" if hasattr(self, 'couleur') else ""
        return f"{self.__class__.__name__}{info_couleur} – aire : {self.aire():.2f}"

class Cercle(Forme, ColorMixin):
    def __init__(self, rayon, couleur="rouge"):
        ColorMixin.__init__(self, couleur)
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2

class Rectangle(Forme, ColorMixin):
    def __init__(self, largeur, hauteur, couleur="bleu"):
        ColorMixin.__init__(self, couleur)
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur

class Triangle(Forme, ColorMixin):
    def __init__(self, base, hauteur, couleur="vert"):
        ColorMixin.__init__(self, couleur)
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur

# --- Classe Carré ---
class Carre(Rectangle):
    """
    Un Carré est un cas particulier de Rectangle où largeur == hauteur.
    """
    def __init__(self, cote, couleur="jaune"):
        super().__init__(largeur=cote, hauteur=cote, couleur=couleur)

class TestFormes(unittest.TestCase):
    def test_aire_cercle(self):
        c = Cercle(3)
        self.assertAlmostEqual(c.aire(), 28.27, places=2)

    def test_aire_rectangle(self):
        r = Rectangle(4, 5)
        self.assertEqual(r.aire(), 20)

    def test_aire_triangle(self):
        t = Triangle(6, 2)
        self.assertEqual(r.aire(), 20)
        
    def test_carre_logique(self):
        c = Carre(4)
        self.assertEqual(c.aire(), 16)
        self.assertIsInstance(c, Rectangle) 

# --- Programme Principal ---
if __name__ == "__main__":
    formes = [
        Cercle(3),                 # Rouge par défaut
        Rectangle(4, 5),           # Bleu par défaut
        Triangle(6, 2),            # Vert par défaut
        Carre(4, couleur="magenta") # Extension Carré avec couleur personnalisée
    ]

    print("--- Affichage des formes (Polymorphisme & Mixin) ---")
    for f in formes:
        print(f)

    print("\n--- Exécution des tests unitaires ---")
    suite = unittest.TestLoader().loadTestsFromTestCase(TestFormes)
    unittest.TextTestRunner(verbosity=2).run(suite)