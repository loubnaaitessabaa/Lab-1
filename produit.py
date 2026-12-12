from typing import List, Optional


class Produit:
    def __init__(self, nom: str, prix: float, quantite: int = 0,
                 tags: Optional[List[str]] = None):
        self.nom = nom
        self.prix = prix
        self.quantite = quantite
        # None bach kol produit ykoun 3ndo liste dyalo (machi liste mchtarka)
        self.tags = tags if tags is not None else []

    def valeur_totale(self) -> float:
        return self.prix * self.quantite

    def _valeurs(self) -> tuple:
        return (self.nom, self.prix, self.quantite, self.tags)

    def __eq__(self, autre: object):
        if autre.__class__ is not self.__class__:
            return NotImplemented
        return self._valeurs() == autre._valeurs()

    __hash__ = None  # bhal @dataclass: produit mutable ma-ykounch hashable

    def __repr__(self):
        return (f"Produit(nom={self.nom!r}, prix={self.prix!r}, "
                f"quantite={self.quantite!r}, tags={self.tags!r})")