# --- Définition des classes (Hiérarchie Animal) ---
class Animal:
    def parler(self):
        # Cette erreur force les sous-classes à définir leur propre méthode
        raise NotImplementedError("Cette méthode doit être redéfinie")

class Chien(Animal):
    def parler(self):
        return "Ouaf !"

class Chat(Animal):
    def parler(self):
        return "Miaou !"

# Extension 1 : Ajouter une classe Vache
class Vache(Animal):
    def parler(self):
        return "Meuh !"

# --- Extension 3 : Duck Typing ---
# Remarque : Robot n'hérite PAS de Animal.
# En Python, tant que la méthode 'parler' existe, cela fonctionne.
class Robot:
    def parler(self):
        return "Bip Boup ! Je suis un robot."

# --- Fonction polymorphe ---
def faire_parler(objet_qui_parle):
    print(objet_qui_parle.parler())

# --- Programme Principal (Main) ---
if __name__ == "__main__":
    # Extension 2 : Stocker tous les animaux (et le robot) dans une collection
    # Nous mélangeons des instances de classes différentes
    liste_entites = [Chien(), Chat(), Chien(), Vache(), Robot()]

    print("--- Début de la communication ---")
    
    for entite in liste_entites:
        # La fonction ne se soucie pas du type de l'objet (Chien, Vache ou Robot),
        # elle veut juste savoir si l'objet sait "parler".
        faire_parler(entite)