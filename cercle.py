import math


class Cercle:
    def __init__(self, rayon: float):
        self.rayon = rayon  # kat-3iyet 3la l-setter

    @staticmethod
    def _valider(valeur: float) -> float:
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")
        return valeur

    @property
    def rayon(self) -> float:
        """Accès au rayon."""
        return self._rayon

    @rayon.setter
    def rayon(self, valeur: float):
        self._rayon = self._valider(valeur)

    @property
    def aire(self) -> float:
        return math.pi * self.rayon ** 2

    @property
    def perimetre(self) -> float:
        return math.tau * self.rayon  # tau = 2 * pi

    def __str__(self):
        return f"Cercle(rayon={self.rayon})"