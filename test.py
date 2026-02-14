from Livre import Livre
from DVD import DVD
from affichage import afficher_catalogue

# 1. Test du Duck Typing
mon_livre = Livre("L'Étranger", 15, "Albert Camus")
mon_dvd = DVD("Inception", 20, 148)

catalogue = [mon_livre, mon_dvd]
afficher_catalogue(catalogue)

# 2. Test de la sécurité (Setter)
try:
    mon_livre.prix = -5
except ValueError as e:
    print(f"Erreur capturée : {e}")