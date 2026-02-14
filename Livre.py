from Media import Media


class Livre(Media):
    def __init__(self, titre, prix, auteur):
        super().__init__(titre, prix)
        self.auteur = auteur

    def __str__(self):
        return f"Livre : {self.titre} par {self.auteur}."