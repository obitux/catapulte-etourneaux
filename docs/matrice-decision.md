# Matrice de décision

Notes de 1 (mauvais) à 5 (très bon). Total = somme des notes × poids.

**Ces notes et ces poids sont une première proposition de Claude**, faite avant tout essai.
Ils sont à corriger par Kevin, puis à revoir après les tests.

## 1. Critères éliminatoires

Une solution qui échoue à l'un d'eux n'entre pas dans la matrice.

- Fonctionne sans personne à bord.
- Rien d'électrique dans le gréement.
- Acceptée par le propriétaire.

La navette à galets, l'épouvantail hissé et les dispositifs anti-pose sont éliminés ici.

## 2. Comparaison pondérée

| Critère | Poids | Catapulte | Boucle rapide (5 m/s) | Boucle lente (2 m/s) | Cris de détresse | Secoueur |
|---|---|---|---|---|---|---|
| Effet de surprise | 5 | 5 | 4 | 3 | 3 | 2 |
| Fiabilité sans surveillance | 4 | 2 | 4 | 4 | 5 | 3 |
| Sécurité | 4 | 2 | 4 | 4 | 5 | 3 |
| Simplicité | 3 | 2 | 3 | 3 | 5 | 3 |
| Discrétion (voisins) | 2 | 4 | 4 | 4 | 2 | 2 |
| Entretien | 2 | 2 | 4 | 4 | 5 | 3 |
| Coût | 1 | 4 | 3 | 3 | 4 | 3 |
| **Total sur 105** | | **63** | **80** | **75** | **88** | **56** |

## 3. Pourquoi ces notes

- **Effet de surprise** : estimé d'après la vitesse et la soudaineté. C'est le critère le
  plus important et **le moins sûr**.
- **Fiabilité** : la catapulte perd des points pour le verrou et le mou qui peut s'emmêler.
- **Sécurité** : la catapulte stocke de l'énergie et part d'un coup, bateau habité.
- **Discrétion** : les cris s'entendent sur tout le ponton.

## 4. Ce que dit la matrice

**Elle ne place pas la catapulte en tête.** Avec 63 points, elle passe derrière les cris de
détresse (88) et la boucle motorisée (80 en rapide, 75 en lente). Avec ces notes, il faudrait un poids supérieur à 22 sur
l'effet de surprise pour que la catapulte dépasse la boucle rapide : ajuster un peu les poids ne suffit pas.

La catapulte se défend autrement : si seule une très forte surprise fait fuir ces
oiseaux, l'effet de surprise devient un **critère éliminatoire**, et les solutions plus
douces sortent. Le fait qu'il faille secouer très fort va dans ce sens, sans le prouver.
L'essai manuel doit trancher : voir la [décision 0001](decisions/0001-catapulte-a-sandow.md).

## 5. Importance de chaque sous-domaine

Classement repris du Domain-Driven Design, pour savoir où mettre l'effort.

| Sous-domaine | Type | Complexité | Choix |
|---|---|---|---|
| Tir et réarmement | **cœur** | forte | concevoir nous-mêmes, prototyper d'abord |
| Pilotage (quand tirer) | support | moyenne | faire simple, sur mesure |
| Sécurité | support | moyenne | sur mesure, jamais optionnel |
| Détection des oiseaux | support | forte | à choisir parmi les [pistes](domaine.md#pistes-de-détection) |
| Alimentation 12 V, treuil, actionneur | générique | faible | acheter du standard |
