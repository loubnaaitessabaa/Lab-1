import functools


def _est_invalide(valeur) -> bool:
    return not isinstance(valeur, (int, float)) or valeur <= 0


def valider_positif(*indices: int):
    """Décorateur qui valide que les arguments aux indices donnés sont positifs."""
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            index_invalide = next(
                (i for i in indices if i < len(args) and _est_invalide(args[i])),
                None,
            )
            if index_invalide is not None:
                raise ValueError(
                    f"L'argument à l'index {index_invalide} doit être un nombre positif."
                )
            return func(*args, **kwargs)
        return wrapper
    return decorator