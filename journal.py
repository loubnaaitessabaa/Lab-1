from pathlib import Path


class JournalTaches:
    def __init__(self, nom_fichier: str = "journal.txt"):
        self.nom_fichier = nom_fichier
        self.fichier = None

    def __enter__(self):
        """Appelé au début du bloc with."""
        self.fichier = Path(self.nom_fichier).open("a", encoding="utf-8")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Appelé à la fin du bloc with."""
        if self.fichier is not None:
            self.fichier.close()
        # Pas de return: les exceptions sont propagées

    def ajouter_tache(self, description: str):
        """Ajoute une tâche au journal."""
        if self.fichier is None:
            raise RuntimeError("Le journal n'est pas ouvert. Utilisez 'with'.")
        print(f"- {description}", file=self.fichier)