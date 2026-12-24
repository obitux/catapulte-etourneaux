# Catapulte à étourneaux

Faire fuir les étourneaux qui se posent dans le gréement d'un voilier habité
(Jeanneau Melody), en faisant monter et descendre très vite un épouvantail le long du pataras.

**[Voir le site du projet](https://obitux.github.io/catapulte-etourneaux/)**, avec un passage simulé en temps réel.

![Cycle de la boucle motorisée](docs/schemas/cycle.svg)

**État : conception.** Rien n'est encore construit ni testé. Tous les chiffres
sont des ordres de grandeur calculés, pas des mesures.

## Principe

1. **Attente** : l'épouvantail est en bas, fixé à un bout sans fin qui passe dans une poulie en haut du mât.
2. **Montée** : un moteur sur le pont entraîne le bout. L'épouvantail monte à 5 m/s, guidé par le pataras.
3. **Descente** : le moteur s'inverse et le ramène, puis recommence si besoin.

Le projet a commencé avec une catapulte à élastique, d'où son nom. Elle a été
[remplacée](docs/decisions/0002-boucle-motorisee-rapide.md) par cette boucle avant d'être construite.

## Documentation

| Document | Contenu |
|---|---|
| [Contexte](docs/contexte.md) | problème, contraintes, ce qu'on ne sait pas encore |
| [Solutions](docs/solutions.md) | toutes les pistes étudiées, retenues ou non |
| [Matrice de décision](docs/matrice-decision.md) | comparaison pondérée |
| [Décision 0002](docs/decisions/0002-boucle-motorisee-rapide.md) | pourquoi la boucle motorisée, et quand y renoncer |
| [Décision 0001](docs/decisions/0001-catapulte-a-sandow.md) | la catapulte, remplacée |
| [Modèle du domaine](docs/domaine.md) | vocabulaire, sous-domaines, états, règles de sécurité |
| [Spécification](docs/specification.md) | dimensions, mécanique, commande, sécurité, essais |
| [Liste d'achats](docs/liste-achats.md) | pièces et budget, par étape |

Les calculs se refont avec `python3 outils/dimensionnement.py`.

Le site est produit par GitHub Pages à partir du dossier `docs/` : modifier un document et
pousser sur `main` suffit. Si le calcul change, regénérer aussi l'animation avec
`--json docs/assets/passage.json`.

## Détection des oiseaux

Le système se déclenche d'abord au bouton. Pour l'automatiser, plusieurs pistes de détection
sont ouvertes : voir [Modèle du domaine](docs/domaine.md#pistes-de-détection).
