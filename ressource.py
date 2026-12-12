import weakref


class Ressource:
    def __init__(self, nom: str):
        self.nom = nom
        self._log("INIT", f"Création de la ressource '{nom}'")
        # Kat-tnada mnin l-objet kayt-détruit, wla mnin kaykhrej l-programme
        self._finalizer = weakref.finalize(
            self, self._log, "DEL", f"Destruction de la ressource '{nom}'"
        )

    @staticmethod
    def _log(etiquette: str, message: str):
        print(f"[{etiquette}] {message}")

    def utiliser(self):
        self._log("USE", f"Utilisation de '{self.nom}'")