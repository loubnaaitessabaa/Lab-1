class Convertisseur:
    taux_eur_dh = 10.9

    @staticmethod
    def _valider_taux(taux: float) -> float:
        if taux <= 0:
            raise ValueError("Le taux doit être positif.")
        return taux

    @classmethod
    def vers_dh(cls, euros: float) -> float:
        """Convertit des euros en dirhams."""
        return euros * cls.taux_eur_dh

    @classmethod
    def depuis_dh(cls, dirhams: float) -> float:
        """Convertit des dirhams en euros."""
        return dirhams / cls.taux_eur_dh

    @classmethod
    def changer_taux(cls, nouveau_taux: float):
        """Modifie le taux de change."""
        cls.taux_eur_dh = cls._valider_taux(nouveau_taux)
    