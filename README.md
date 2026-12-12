# 🐍 Exercices Python : Programmation Orientée Objet

Collection d'exercices pratiques en Python pour maîtriser la **programmation orientée objet (POO)** et les concepts avancés du langage : attributs de classe, propriétés, dataclasses, surcharge d'opérateurs, gestionnaires de contexte, décorateurs, etc.

Chaque exercice est autonome, commenté et accompagné d'un petit exemple d'utilisation.

## 📚 Contenu

| Exercice | Concepts illustrés |
|---|---|
| `CompteurPage` | Attributs de classe vs attributs d'instance |
| `Article` | Méthodes d'instance, validation avec `ValueError`, `__str__` |
| `Contact` | `@property`, `__repr__` |
| `Carnet` | Composition, list comprehension, `__len__` |
| `Cercle` | `@property` avec setter, validation, module `math` |
| `JournalTaches` | Gestionnaire de contexte (`__enter__` / `__exit__`), fichiers |
| `Convertisseur` | `@staticmethod` et `@classmethod` |
| `Ressource` | Cycle de vie d'un objet (`__init__` / `__del__`) |
| `Vecteur2D` | Surcharge d'opérateurs (`+`, `-`, `*`, `==`) |
| `Produit` | `@dataclass`, `field(default_factory=...)` |
| `valider_positif` | Décorateurs avec arguments, `functools.wraps` |

## 🚀 Prérequis

- Python **3.8** ou supérieur
- Aucune dépendance externe (bibliothèque standard uniquement)

## ▶️ Utilisation

1. Cloner le dépôt :

   ```bash
   git clone https://github.com/<votre-utilisateur>/<nom-du-depot>.git
   cd <nom-du-depot>
   ```

2. Lancer un exercice :

   ```bash
   python nom_du_fichier.py
   ```

## 💡 Exemple

```python
from dataclasses import dataclass, field
from typing import List


@dataclass
class Produit:
    nom: str
    prix: float
    quantite: int = 0
    tags: List[str] = field(default_factory=list)

    def valeur_totale(self) -> float:
        return self.prix * self.quantite


p = Produit("Stylo", 2.5, 10, ["bureau"])
print(p)                 # Produit(nom='Stylo', prix=2.5, quantite=10, tags=['bureau'])
print(p.valeur_totale()) # 25.0
```

## 📁 Structure du projet

```
.
├── README.md
├── compteur_page.py
├── article.py
├── contact.py
├── carnet.py
├── cercle.py
├── journal_taches.py
├── convertisseur.py
├── ressource.py
├── vecteur2d.py
├── produit.py
└── decorateurs.py
```

## 🎯 Objectifs pédagogiques

- Comprendre la différence entre état de classe et état d'instance
- Encapsuler et valider des données avec les propriétés
- Utiliser les *méthodes spéciales* (dunder methods) pour rendre ses classes "pythoniques"
- Gérer proprement les ressources avec `with`
- Écrire des décorateurs réutilisables

## 🤝 Contribuer

Les suggestions sont les bienvenues : ouvrez une *issue* ou proposez une *pull request*.

## 📄 Licence

Ce projet est distribué sous licence **MIT**. Vous pouvez l'utiliser et le modifier librement.
