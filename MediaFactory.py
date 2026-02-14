from DVD import DVD
from Livre import Livre


class MediaFactory:
    TYPES = {
        "livre": Livre,
        "dvd" : DVD
    }

    @classmethod
    def creer_depuis_dict(cls, donnees):
        # On extrait le type et on garde le reste pour le constructeur
        type_media = donnees.pop("type")
        classe_cible = cls.TYPES.get(type_media)

        if not classe_cible:
            raise ValueError(f"Type inconnu : {type_media}")

        # Le **donnees passe titre, prix, auteur/duree automatiquement !
        return classe_cible(**donnees)