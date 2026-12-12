class CompteurPage:
    total_visites = 0

    @staticmethod
    def _incrementer_total():
        CompteurPage.total_visites += 1

    def __init__(self, nom_page):
        self.nom_page = nom_page
        self.visites = 0
        self._incrementer_total()  # l-creation kat-t7seb f total global

    def ajouter_visite(self):
        self.visites += 1
        self._incrementer_total()

    def afficher_statistiques(self):
        return (
            f"Page '{self.nom_page}': {self.visites} visites. "
            f"Total global: {CompteurPage.total_visites}"
        )