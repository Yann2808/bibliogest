class Media:
    def __init__(self, titre, prix):
        self.titre = titre
        self.prix = prix

    @property
    def prix(self):
        return self._prix

    @prix.setter
    def prix(self, prix):
        if prix < 0:
            raise ValueError("Le prix doit être supérieur à 0 !")
        self._prix = prix