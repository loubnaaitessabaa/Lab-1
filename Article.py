from dataclasses import dataclass


@dataclass
class Article:
    reference: str
    designation: str
    prix_ht: float
    stock: int

    @property
    def valeur_stock(self) -> float:
        """Valeur totale du stock en HT."""
        return self.prix_ht * self.stock

    def ajouter_stock(self, quantite: int):
        """Ajoute une quantité au stock actuel."""
        if quantite < 0:
            raise ValueError("La quantité ajoutée ne peut pas être négative.")
        self.stock += quantite

    def __str__(self):
        return (
            f"[{self.reference}] {self.designation} - "
            f"Stock: {self.stock} - Prix HT: {self.prix_ht:.2f}€"
        )