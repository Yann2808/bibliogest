from Media import Media


class DVD(Media):
    def __init__(self, titre, prix, duree):
        super().__init__(titre, prix)
        self.duree = duree

    def __str__(self):
        return f"DVD : {self.titre} ({self.duree} minutes)."