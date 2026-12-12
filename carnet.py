class Carnet:
    def __init__(self):
        self.contacts = []

    def ajouter(self, contact: Contact):
        self.contacts.append(contact)

    def chercher(self, nom_partiel: str) -> list:
        """Retourne la liste des contacts dont le nom contient la chaîne donnée."""
        motif = nom_partiel.lower()
        return list(filter(lambda c: motif in c.nom.lower(), self.contacts))

    def __len__(self):
        return len(self.contacts)

    def __iter__(self):
        return iter(self.contacts)
    