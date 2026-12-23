# Catapulte à étourneaux

Faire fuir les étourneaux qui se posent dans le gréement d'un voilier habité
(Jeanneau Melody), en propulsant un épouvantail le long du pataras.

**[Voir le site du projet](https://obitux.github.io/catapulte-etourneaux/)**, avec le tir simulé en temps réel.

![Cycle de la catapulte](docs/schemas/cycle.svg)

**État : conception.** Rien n'est encore construit ni testé. Tous les chiffres
sont des ordres de grandeur calculés, pas des mesures.

## Principe

1. **Armé** : l'épouvantail est verrouillé en bas, le sandow est tendu depuis la tête de mât.
2. **Tir** : le verrou s'ouvre, le sandow propulse l'épouvantail vers le haut, guidé par le pataras.
3. **Repos** : il retombe et pend à mi-hauteur, retenu par le sandow.
4. **Retour** : un treuil le tire en bas, ce qui retend aussi le sandow.

## Documentation

| Document | Contenu |
|---|---|
| [Contexte](docs/contexte.md) | problème, contraintes, ce qu'on ne sait pas encore |
| [Solutions](docs/solutions.md) | toutes les pistes étudiées, retenues ou non |
| [Matrice de décision](docs/matrice-decision.md) | comparaison pondérée |
| [Décision 0001](docs/decisions/0001-catapulte-a-sandow.md) | pourquoi la catapulte, et quand y renoncer |
| [Modèle du domaine](docs/domaine.md) | vocabulaire, sous-domaines, états, règles de sécurité |
| [Spécification](docs/specification.md) | dimensions, mécanique, commande, sécurité, essais |
| [Liste d'achats](docs/liste-achats.md) | pièces et budget, par étape |

Les calculs se refont avec `python3 outils/dimensionnement.py`.

Le site est produit par GitHub Pages à partir du dossier `docs/` : modifier un document et
pousser sur `main` suffit. Si le calcul change, regénérer aussi l'animation avec
`--json docs/assets/tir.json`.

## Détection des oiseaux

La catapulte se déclenche d'abord au bouton. Pour l'automatiser, plusieurs pistes de détection
sont ouvertes : voir [Modèle du domaine](docs/domaine.md#pistes-de-détection).
