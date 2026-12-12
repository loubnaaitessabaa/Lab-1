from dataclasses import dataclass


@dataclass
class Vecteur2D:
    x: float
    y: float

    def _combiner(self, autre: "Vecteur2D", signe: int) -> "Vecteur2D":
        return Vecteur2D(self.x + signe * autre.x, self.y + signe * autre.y)

    def __add__(self, autre: "Vecteur2D") -> "Vecteur2D":
        return self._combiner(autre, 1)

    def __sub__(self, autre: "Vecteur2D") -> "Vecteur2D":
        return self._combiner(autre, -1)

    def __mul__(self, scalaire: float) -> "Vecteur2D":
        return Vecteur2D(self.x * scalaire, self.y * scalaire)