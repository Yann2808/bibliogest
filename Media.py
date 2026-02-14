class Media:
    def __init__(self, titre, prix):
        self.titre = titre
        self._prix = prix

        @property
        def prix(self):
            return self._prix

        @prix.setter
        def prix(self, prix):
            self._prix = prix