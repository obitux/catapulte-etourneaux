# 0002. Passer à la boucle motorisée rapide

- **Date** : 24 décembre 2026
- **Statut** : acceptée, à confirmer par l'essai manuel
- **Décideur** : Kevin
- **Remplace** : [décision 0001](0001-catapulte-a-sandow.md)

## Contexte

La [matrice de décision](../matrice-decision.md) donne 80 points à la boucle rapide contre 63 à la catapulte.
La catapulte misait tout sur la brutalité du départ, au prix d'un verrou, d'une énergie stockée et d'un mou
difficiles à fiabiliser.

## Décision

Un bout sans fin tourne entre une poulie hissée par la drisse libre et une poulie motorisée sur le pont.
L'épouvantail, fixé à un brin et guidé par le pataras, monte et redescend à 5 m/s.

## Ce qu'on gagne, ce qu'on perd

Valeurs calculées, pas mesurées.

| | Boucle à 5 m/s | Catapulte |
|---|---|---|
| Les 3 premiers mètres | 0,85 s | 0,36 à 0,5 s |
| Montée complète | 2,7 s | 1,1 s, sandow fort |
| Nouveau passage | tout de suite | après 2 min 30 |
| Énergie stockée avant le départ | presque aucune | 61 à 101 J |
| Énergie de l'épouvantail à pleine vitesse | 4,4 J | environ 18 à 39 J |

## Conséquences

- Plus de verrou, de sandow de propulsion, de mou à gérer ni d'extracteur.
- Les points délicats deviennent l'adhérence du bout mouillé, l'emmêlement des deux brins et l'arrêt en haut.
- La drisse, les mousquetons et l'épouvantail prévus pour la catapulte restent valables.

## Essai manuel avant de motoriser

Toujours sans acheter de moteur, en deux temps : l'épouvantail hissé à la main avec la drisse, puis la boucle
entraînée par une visseuse, pour atteindre la vraie vitesse.
[Montage détaillé](../specification.md#montage-de-létape-a).

**On continue si**, sur plusieurs passages :

- les oiseaux des haubans partent aussi, pas seulement ceux de la tête de mât ;
- ils restent partis assez longtemps pour que ce soit utile (Kevin en jugera d'après les délais de retour) ;
- l'épouvantail coulisse sans se coincer et ne touche rien en tête de mât.

**On revoit tout si** les haubans restent occupés à 5 m/s. Un échec à la main, vers 2 m/s, ne suffit pas pour
conclure. La catapulte ne redevient intéressante que si les oiseaux ignorent la boucle mais fuient un départ
plus brutal : sa [spécification](https://github.com/obitux/catapulte-etourneaux/blob/b1ca9fd/docs/specification.md) reste dans l'historique.
