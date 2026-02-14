from Livre import Livre
from DVD import DVD
from MediaFactory import MediaFactory
from affichage import afficher_catalogue

# 1. Test du Duck Typing
#mon_livre = Livre("L'Étranger", 15, "Albert Camus")
#mon_dvd = DVD("Inception", 20, 148)

#catalogue = [mon_livre, mon_dvd]
#afficher_catalogue(catalogue)

# 2. Test de la sécurité (Setter)
#try:
    #mon_livre.prix = -5
#except ValueError as e:
    #print(f"Erreur capturée : {e}")

# ========================================

data_biblio = [
    {"type": "livre", "titre": "L'Alchimiste", "prix": 10, "auteur": "Paulo Coelho"},
    {"type": "dvd", "titre": "Interstellar", "prix": 25, "duree": 169},
    {"type": "livre", "titre": "Le Petit Prince", "prix": 8, "auteur": "Antoine de Saint-Exupéry"}
]

# Transformation des dictionnaires en vrais objets
catalogue = [MediaFactory.creer_depuis_dict(item) for item in data_biblio]

# Utilisation de votre fonction d'affichage
print("--- Catalogue Automatisé ---")
afficher_catalogue(catalogue)