from dataclasses import dataclass


@dataclass(repr=False, eq=False)
class Contact:
    nom: str
    telephone: str
    email: str

    @property
    def initiale(self) -> str:
        """Retourne la première lettre du nom en majuscule."""
        return self.nom[:1].upper()

    def __repr__(self):
        return f"Contact(nom='{self.nom}', email='{self.email}')"