# Solutions étudiées

| Solution | Statut |
|---|---|
| [Boucle motorisée](#boucle-motorisée) | **retenue**, version rapide ([décision 0002](decisions/0002-boucle-motorisee-rapide.md)) |
| [Catapulte à sandow](#catapulte-à-sandow) | abandonnée avant essai |
| [Cris de détresse](#cris-de-détresse) | complément possible |
| [Secoueur de gréement](#secoueur-de-gréement) | écartée |
| [Autres pistes](#autres-pistes) | écartées |

## Boucle motorisée

Un bout fin sans fin passe dans une poulie en haut (hissée par la drisse) et sur une
poulie motorisée en bas. L'épouvantail, fixé à un brin, monte et descend.

- **Pour** : une seule pièce motrice, retour intégré, passages répétés, patine en cas de blocage.
- **Contre** : moins surprenant ; 6 s de montée à 2 m/s, 2,7 s à 5 m/s. Le bout peut patiner
  une fois mouillé, et les deux brins peuvent s'emmêler.

**Version retenue : 5 m/s.** Détails dans la [spécification](specification.md).

## Catapulte à sandow

Une drisse libre tient le haut d'un sandow près de la tête de mât. L'épouvantail est
fixé à l'autre bout et coulisse sur le pataras avec deux mousquetons de foc. On le tire
en bas, on le verrouille, puis on le lâche.

**Retour automatique**, avec un seul treuil :

1. le treuil tire l'épouvantail en bas jusqu'au verrou, ce qui tend le sandow ;
2. verrou fermé, il redonne du mou au bout de rappel, rangé dans un seau ;
3. le verrou s'ouvre et l'épouvantail part ;
4. le bout de rappel limite la course sous la tête de mât, avec un amortisseur en sandow.

**Ordres de grandeur**, sans frottement ni masse du sandow, pour un épouvantail de
400 g, une course de 11 m et un sandow de 5,5 m au repos :

| Grandeur | Valeur |
|---|---|
| Tension en bas | 25 N (environ 2,5 kg) |
| Énergie stockée | ½ × 25 × 5,5 ≈ 69 J |
| Énergie pour atteindre le haut | 0,4 × 9,81 × 11 ≈ 43 J |
| Vitesse quand le sandow se détend | ≈ 15 m/s (55 km/h) |

Il faut un sandow de 5 mm : d'après la fiche Marlow, un 4 mm ne donne que 13 à 20 N à 100 %
d'allongement. Un gros sandow stockerait beaucoup trop d'énergie. Calcul détaillé, pertes
comprises, dans la [spécification de la catapulte](https://github.com/obitux/catapulte-etourneaux/blob/b1ca9fd/docs/specification.md#5-dimensionnement).

- **Pour** : départ brutal, rien ne bouge avant le tir, moteur peu puissant.
- **Contre** : verrou et gestion du mou à fiabiliser, énergie stockée, sandow qui
  s'use (UV, tension prolongée), un seul tir par réarmement.

## Cris de détresse

Salves de cris d'étourneaux à rythme variable. L'effet sur le bateau n'est pas consigné ici.

- **Pour** : aucune mécanique, portée sur tout le gréement.
- **Contre** : gêne pour les voisins, accoutumance possible.

## Secoueur de gréement

Un moteur d'essuie-glace tire sur un hauban par à-coups. **Écartée** : il faut déjà
secouer très fort à la main ; le moteur serait gros, bruyant et fatiguerait le gréement.

## Autres pistes

| Piste | Raison |
|---|---|
| Épouvantail hissé au-dessus du mât (cerf-volant, guidon) | refusée par Kevin |
| Empêcher la pose (pics, fils, tubes) | refusée par Kevin |
| Navette à galets motorisée | compliquée, patine sur câble mouillé, électrique dans le gréement |
| Catapulte lancée depuis le bas | retombe en chute libre vers le cockpit |
| Ultrasons | les oiseaux ne les entendent pratiquement pas |
| Hibou en plastique, CD | accoutumance en quelques jours |
| Laser | dangereux pour les yeux et les aéronefs |
