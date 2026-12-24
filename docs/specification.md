# Spécification du système, version 2

- **Date** : 24 décembre 2026
- **Statut** : proposition, à valider par Kevin
- **Base** : [décision 0002](decisions/0002-boucle-motorisee-rapide.md), vocabulaire et règles du
  [modèle du domaine](domaine.md)
- **Remplace** : la [version 1](https://github.com/obitux/catapulte-etourneaux/blob/b1ca9fd/docs/specification.md), écrite pour la catapulte

> **Rien n'est mesuré.** Les cotes viennent de fiches du Melody et les performances d'un calcul.
> Les choix marqués **(proposé)** ont été faits en rédigeant et restent à confirmer.

## 1. En bref

Un épouvantail de 350 g est fixé à un bout sans fin. Un moteur sur le pont le fait monter de 11 m le long du
pataras en moins de 3 secondes, puis redescendre, autant de fois qu'il le faut.

![Vue d'ensemble à l'échelle](schemas/vue-ensemble.svg)

| Grandeur | Valeur retenue |
|---|---|
| Course | 11,2 m |
| Vitesse | 5 m/s |
| Montée | 2,7 s, dont les 3 premiers mètres en 0,85 s |
| Boucle | 27,7 m de bout de 3 mm, tendue à 30 N par brin |
| Effort sur le bout | 5,5 N en croisière, 13,5 N au démarrage |
| Moteur | 12 V, 150 W, poulie de 40 mm sans réducteur |
| Alimentation | 12 V du bord, moins de 3 Ah par jour |
| Budget | ≈ 65 € pour l'essai manuel, ≈ 665 € au total, hors détection ([détail](liste-achats.md)) |

**Trois points à retenir :**

1. **On ne sait pas si 5 m/s suffisent à faire fuir ces oiseaux.** C'est la seule question de l'essai manuel.
2. **Le bout mouillé peut patiner.** La limite calculée est de 18 N, pour 13,5 N nécessaires : la marge est faible.
3. **Les deux brins filent en sens inverse, à 3 cm l'un de l'autre.** Un anneau sur l'épouvantail les empêche de
   s'emmêler ; c'est à vérifier avec du vent.

## 2. Périmètre

**Inclus** : la boucle, le poste bas, la commande, la sécurité, le raccordement à la détection.

**Exclus** : la détection elle-même ([pistes](domaine.md#pistes-de-détection)), les cris de détresse, l'usage en
navigation, la catapulte.

### Étapes

| Étape | Contenu | On passe à la suite si |
|---|---|---|
| **A. Essai manuel** | A1 à la main avec la drisse, puis A2 avec la boucle et une visseuse | les critères de la décision 0002 sont remplis |
| **B. Motorisation** | poste bas, moteur, bouton | 50 passages à vitesse réduite puis 50 à 5 m/s, sans intervention |
| **C. Automatisation** | détection, vent, présence à bord | deux semaines de marche surveillée |

L'essai A doit se faire **cet hiver, tant que les étourneaux sont là**.

### Montage de l'étape A

Une seule question : **les oiseaux fuient-ils, haubans compris ?** Aucun moteur n'est acheté.

**A1. À la main, avec la drisse (≈ 15 €)**

1. Accrocher l'épouvantail au pataras par ses deux mousquetons.
2. Frapper la drisse libre en haut de l'épouvantail et un bout de rappel en bas.
3. Faire une marque sur la drisse pour s'arrêter 1,8 m sous le haut du pataras.
4. Attendre que les oiseaux se posent, puis hisser le plus vite possible.
5. Redescendre avec le bout de rappel, et recommencer.

À la main, on atteint sans doute 2 m/s environ. **Si les oiseaux partent, c'est déjà gagné** : la boucle à 5 m/s devrait
faire au moins aussi bien. **S'ils restent, on ne conclut rien** et on passe à A2.

**A2. À la vraie vitesse, avec une visseuse (≈ 50 € de plus)**

1. Passer le bout de 3 mm dans la poulie haute, la hisser avec la drisse, mousqueton sur le pataras.
2. Attacher la visseuse à la cadène, poulie de 70 mm dans le mandrin. Passer le bout dans sa gorge et nouer la boucle.
3. Attacher l'épouvantail à un brin et passer l'autre dans son anneau.
4. Tendre avec la drisse, juste assez pour que le bout ne patine pas.
5. Faire dix passages lents, en première vitesse, sans oiseaux.
6. Passer en deuxième vitesse. **Relâcher la gâchette aux deux tiers de la montée** : la main réagit en
   0,3 s environ, soit 1,5 m à cette vitesse.
7. Inverser le sens pour redescendre, doucement.

Une visseuse courante donne 1 400 à 1 900 tr/min en deuxième vitesse, soit 5 à 7 m/s avec cette poulie. Commencer avec
la gâchette à moitié.

**Se faire oublier compte.** Si les oiseaux partent parce qu'ils voient quelqu'un, l'essai ne prouve rien. Pour A1, attendre
sans bouger qu'ils se reposent. Pour A2, on peut aussi tirer la gâchette depuis la descente, avec une ficelle.

**Précautions** : cheveux attachés, pas de gants ni de manches larges près de la poulie, personne d'autre à moins de 1 m du
pataras, visseuse débranchée de sa batterie dès qu'on touche au bout.

## 3. Hypothèses à vérifier à bord

| N° | Hypothèse | Comment vérifier | Si c'est faux |
|---|---|---|---|
| H1 | pataras de 15,1 m, pied à 5,2 m du mât : **valeur retenue par Kevin** | bout témoin hissé avec la drisse | recouper ou rallonger la boucle, refaire le calcul |
| H2 | câble de 6 à 7 mm | pied à coulisse | changer de mousquetons |
| H3 | **pataras d'une seule pièce** : ni patte d'oie, ni isolateur, ni antenne | jumelles | **bloquant** : course réduite ou autre guide |
| H4 | une drisse libre sort près du pataras en tête de mât | hisser un poids témoin | utiliser la balancine |
| H5 | rien ne dépasse à moins de 1 m du haut du pataras | photo au zoom | abaisser la poulie haute |
| H6 | bôme, taud et panneaux n'approchent pas le pataras de moins de 0,6 m | mètre | réduire ou réorienter l'épouvantail |
| H7 | le ridoir ou le tendeur du pataras finit sous 1,2 m | mètre | remonter la position d'attente |

La hauteur du mât (cote I, 14,17 m) et la cote J (4,51 m) viennent de
[Wikipedia](https://en.wikipedia.org/wiki/Melody_34) et concordent avec
[boat-specs](https://www.boat-specs.com/jeanneau/melody-deep-draft) (14,15 m et 4,5 m). Aucune source ne
donne la longueur du pataras : 15,1 m est calculé en plaçant son pied à 5,2 m du mât.

## 4. Exigences

| N° | Exigence | Vérification |
|---|---|---|
| E1 | L'épouvantail monte d'au moins 10 m, dont les 3 premiers en 1 s au plus | vidéo au ralenti, repères sur le pataras |
| E2 | Il s'arrête à 0,5 m au moins sous la poulie haute | 20 passages, bout sec puis mouillé |
| E3 | Un nouveau passage peut partir moins de 10 s après le précédent | chronomètre |
| E4 | Rien d'électrique au-dessus du poste bas | inspection |
| E5 | Installation et dépose sans monter au mât, en moins de 15 min | essai chronométré |
| E6 | Le bout patine avant que l'effort dépasse 50 N | peson, épouvantail bloqué à la main, vitesse réduite |
| E7 | Une coupure de courant arrête tout, et rien ne repart seul à pleine vitesse | couper le 12 V à chaque état |
| E8 | Toutes les [règles de sécurité](domaine.md#règles-à-ne-jamais-enfreindre) sont respectées | essai de chaque règle, une par une |
| E9 | Le système fonctionne au bouton, sans la détection | essai Wi-Fi coupé |
| E10 | Aucun oiseau blessé | vidéo des 30 premiers passages avec oiseaux |
| E11 | Le poste bas résiste à la pluie et aux embruns | jet d'eau, puis ouverture du coffret |

## 5. Dimensionnement

Calcul fait par [`outils/dimensionnement.py`](../outils/dimensionnement.py), à relancer avec les
cotes mesurées :

```bash
python3 outils/dimensionnement.py --pataras 14.6
```

Il compte 2 N de frottement, la traînée de l'air et une accélération de 10 m/s². Il ignore le vent.

### Vitesse

| Vitesse | 3 m en | Montée | Effort maximal | Puissance maximale | Énergie de l'épouvantail |
|---|---|---|---|---|---|
| 2 m/s | 1,60 s | 5,8 s | 13,2 N | 26 W | 0,7 J |
| 3,5 m/s | 1,03 s | 3,5 s | 13,3 N | 47 W | 2,1 J |
| **5 m/s** | 0,85 s | 2,7 s | 13,5 N | 67 W | 4,4 J |

![Montée calculée](schemas/profil-passage.svg)

L'effort dépend surtout de l'accélération : aller plus vite demande un moteur plus puissant, pas plus de force.

### Moteur

| Grandeur | Calcul | Valeur |
|---|---|---|
| Régime | 5 m/s sur une poulie de 40 mm | 2 390 tr/min |
| Couple maximal | 13,5 N × 20 mm | 0,27 N·m |
| Couple nominal d'un 150 W à 2 750 tr/min | puissance ÷ vitesse de rotation | ≈ 0,52 N·m |
| Courant | rendement supposé de 65 % | 3,5 A en croisière, 8,6 A au démarrage |

La force ne manque pas. La marge de vitesse est plus mince, environ 15 %, et la tension baisse au démarrage : à vérifier
sur table, avec une batterie à moitié chargée.

### Adhérence du bout

Le bout fait un demi-tour sur la poulie motrice. Avec 30 N par brin, il patine au-delà de :

| État | Frottement supposé | Limite | Besoin |
|---|---|---|---|
| Sec, gorge caoutchoutée | 0,4 | 33 N | 13,5 N |
| Mouillé | 0,2 | 18 N | 13,5 N |

Ce patinage est aussi une protection : il limite l'effort si l'épouvantail se coince. S'il patine trop sous la pluie, démarrer
plus doucement avant de tendre davantage. La drisse porte 60 N, soit environ 6 kg.

## 6. Mécanique

### Épouvantail et poulie haute

![Poulie haute et épouvantail](schemas/epouvantail.svg)

| Élément | Spécification |
|---|---|
| Épouvantail | triangle de tissu sombre de 0,5 m sur jonc de fibre, rubans légers, **350 g au plus** tout compris |
| Guidage | deux mousquetons de foc en **bronze**, plus tendre que l'inox : c'est le mousqueton qui s'use, pas le pataras **(proposé)** |
| Attache | nœuds sur le brin porteur, en haut et en bas de l'épouvantail |
| Anneau | sur le côté de l'épouvantail, laisse filer le brin libre sans qu'il s'emmêle **(proposé)** |
| Nez | mousse souple, 5 cm au moins, devant le premier mousqueton |
| Poulie haute | réa de 29 mm, hissée par la drisse porteuse, mousqueton sur le pataras contre la vrille |
| Tampon | mousse sous la poulie haute, butée de secours |

### Poste bas

À partir de l'étape B.

![Poste bas](schemas/poste-bas.svg)

| Élément | Spécification |
|---|---|
| Poulie motrice | Ø 40 mm, gorge en V garnie de caoutchouc, montée sur l'axe du moteur |
| Moteur | à balais, 12 V, 150 W, 2 750 tr/min, sans réducteur : on peut le faire tourner à la main **(proposé)** |
| Tendeur | sandow de 8 mm entre la platine et la cadène, tient la boucle à 30 N par brin |
| Platine | PEHD 10 mm, porte le moteur, sans serrer le pataras |
| Capot | couvre la poulie, contact qui coupe le moteur à l'ouverture |
| Contact bas | confirme la position d'attente et remet le compteur à zéro à chaque passage |
| Bout | polyester tressé de 3 mm, gaine non glissante, jonction épissée ou cousue |

La jonction du bout doit rester entre l'épouvantail et le haut du brin libre, à un endroit qui ne passe sur aucune poulie :
la placer au niveau de l'attache de l'épouvantail.

## 7. Électricité et commande

```mermaid
flowchart LR
  B[12 V du bord] --> F[Fusible 15 A]
  F --> R[Relais de puissance]
  F --> C[Convertisseur 5 V]
  C --> E[ESP32]
  AU[Arrêt d'urgence et capot] -->|coupent la bobine| R
  R --> H[Pont en H] --> M[Moteur]
  E --> H
  M -->|vitesse, courant| E
  K[Contact de position basse] --> E
  X[Bouton, vent, descente] --> E
  E --> L[Voyant et buzzer]
```

- L'arrêt d'urgence et le capot coupent le moteur par câblage, sans passer par le programme.
- Un contact débranché se lit comme « départ interdit ».
- Consommation estimée : 2 Ah par jour en veille, plus environ 0,5 Ah pour 20 salves.

### Passage

Les états sont ceux du [modèle du domaine](domaine.md#états).

| Moment | Action | Fin de l'action |
|---|---|---|
| Montée | accélérer, puis tenir 5 m/s | freinage à partir de 9,9 m, arrêt à 11,2 m |
| Descente | même profil, puis 0,5 m/s sur le dernier mètre | contact bas ; défaut après 8 s |
| Patinage | comparer la distance comptée et le contact bas | plus de 0,5 m d'écart : vitesse réduite ; plus de 1 m : défaut |
| Mise sous tension | retour lent, 0,5 m/s | contact bas ; défaut après 30 s |

À la montée, un patinage laisse l'épouvantail plus bas que prévu : il ne peut pas pousser l'épouvantail au-delà de l'arrêt haut.

### Quand partir

```mermaid
sequenceDiagram
  participant D as Détection (à choisir)
  participant P as Pilotage (ESP32)
  participant B as Boucle
  Note over B: Attente
  D->>P: arrivee
  P->>B: salve de 2 passages, environ 15 s
  Note over P: attendre 30 s
  alt départ reçu
    D->>P: depart
    Note over P: fin de la visite
  else toujours là
    P->>B: nouvelle salve (3 au plus)
  end
```

| Réglage (proposé) | Valeur |
|---|---|
| Passages par salve | 1 à 3, tirés au hasard contre l'accoutumance |
| Salves par visite | 3 |
| Salves par jour | 20 |
| Plage horaire | du lever au coucher du soleil |
| Vent maximal, mesuré au pont | 8 m/s |
| Avertissement avant un départ | bip et voyant pendant 1 s |

### Raccordement

L'ESP32 reçoit les événements en HTTP sur le réseau local, protégé par un jeton. N'importe quelle détection
peut donc s'y brancher : il lui suffit d'envoyer une requête à l'arrivée et une au départ.

| Appel | Rôle |
|---|---|
| `POST /evenement` | arrivée ou départ |
| `POST /lancer`, `/arreter` | commandes manuelles, soumises aux mêmes sécurités |
| `GET /etat` | état, défaut, nombre de passages, vent |

Sans réseau, aucun événement n'arrive : l'épouvantail reste en attente.

## 8. Sécurité

| Risque | Gravité | Réduction | Ce qui reste |
|---|---|---|---|
| Doigts, cheveux ou cordon pris dans la poulie | moyenne | capot à contact, effort limité par le patinage, arrêt d'urgence à portée | essai A2, sans capot |
| Personne touchée par l'épouvantail | faible à moyenne | attente à 1,5 m, nez en mousse, 4,4 J à pleine vitesse, bip avant le départ, blocage si la descente est ouverte | quelqu'un monte à bord : affichette au portillon |
| **Oiseau percuté** | forte | nez en mousse, 350 g au plus, vidéo des premiers passages | **possible**, risque accepté par Kevin |
| Choc en tête de mât | moyenne | arrêt compté, remise à zéro en bas, garde de 1 m, tampon | faible |
| Brins emmêlés | moyenne | anneau, mousqueton anti-vrille, vent limité, arrêt sur effort | à surveiller |
| Rupture du bout | moyenne | contrôle chaque semaine, zone dégagée sous l'épouvantail | 350 g tombent le long du pataras |
| Usure du pataras | forte | mousquetons bronze, inspection du câble tous les 200 passages | à surveiller : bien plus de passages qu'avec la catapulte |
| Oubli avant de naviguer | forte | flamme rouge, dépose dans la liste d'appareillage | erreur humaine |

**Arrêter tout de suite** si un oiseau est touché, si un brin du pataras est marqué, ou si le moteur démarre
sans commande.

**À demander à la capitainerie** avant l'étape C : l'accord pour un dispositif mobile automatique et
le bruit admis. Aucune règle propre aux ports n'a été trouvée. D'autres espèces, dont des espèces
protégées, peuvent aussi se poser là.

## 9. Installation et dépose

Procédure du système motorisé, à partir de l'étape B. Pour l'étape A, voir son [montage](#montage-de-létape-a).

**Installer**

1. 12 V coupé, arrêt d'urgence enfoncé.
2. Accrocher la poulie haute et l'épouvantail au pataras, boucle déjà en place.
3. Hisser la poulie avec la drisse, jusqu'à 0,8 m du haut du pataras (repère sur la drisse).
4. Passer le bout sur la poulie motrice, accrocher le tendeur à la cadène, refermer le capot.
5. Vérifier la tension au peson : 30 N par brin.
6. Dégager la zone, remettre le 12 V, laisser faire le retour lent, puis un passage à vitesse réduite.

**Déposer** : couper le 12 V, décrocher le tendeur, amener la drisse. Tout redescend sans monter au mât.

## 10. Plan d'essais

| Ordre | Étape | Essai | Critère |
|---|---|---|---|
| 1 | A1 | À bord, sans oiseaux : 5 montées à la main | rien ne coince, rien ne touche en tête de mât |
| 2 | A1 | **Avec oiseaux : 10 montées à la main sur plusieurs jours** | noter combien partent, et d'où |
| 3 | A2 | Visseuse, sans oiseaux : 10 passages lents, puis 10 rapides | vitesse d'au moins 4,5 m/s, aucun emmêlement |
| 4 | A2 | **Avec oiseaux : 10 passages rapides sur plusieurs jours** | critères de la décision 0002, E10 |
| 5 | B | Sur table : régime, courant, tension de batterie | 5 m/s tenus sous 11,5 V |
| 6 | B | Adhérence, bout sec puis mouillé, au peson | au moins 15 N mouillé, E6 |
| 7 | B | À bord : 50 passages à 2 m/s, puis 50 à 5 m/s | E1, E2, E3, aucune intervention |
| 8 | B | Chaque règle de sécurité, une par une | E7, E8 |
| 9 | C | Marche automatique surveillée, deux semaines | 95 % de salves réussies |

À noter pour chaque passage avec oiseaux : heure, vent, vitesse, nombre d'oiseaux par zone (tête de mât, pataras,
haubans), combien partent, délai de retour. C'est ce qui dira s'ils s'habituent.

Si l'essai 2 réussit pleinement, l'étape A2 devient facultative. **Kevin décide au vu des essais 2 et 4 si on achète la suite.**

## 11. Décisions de Kevin

**Prises le 24 décembre 2026**

- La boucle motorisée rapide remplace la catapulte.

**Prises le 23 décembre 2026, toujours valables**

- La première étape se fait sans moteur, avec un minimum de matériel et de coût.
- Le risque de toucher un oiseau posé sur le pataras est accepté. Le nez en mousse et la vidéo des
  premiers passages restent obligatoires.
- Le système peut fonctionner quand quelqu'un est à bord, si la descente est fermée.
- La longueur de 15,1 m sert de base pour le pataras.

**Reportée après l'essai manuel** : la durée sans oiseaux qui justifie de motoriser. Kevin en jugera
d'après les délais de retour notés aux essais 2 et 4. Aucun seuil n'est fixé d'avance.

## Sources

- Bateau : [Wikipedia](https://en.wikipedia.org/wiki/Melody_34), [boat-specs](https://www.boat-specs.com/jeanneau/melody-deep-draft).
- Vitesse des visseuses : [Bosch PSB 18V-60](https://www.bosch-diy.com/fr/fr/p/psb18v-60-06039d7303) (1 900 tr/min),
  [Makita HP488D](https://www.castorama.fr/mkp/perceuse-visseuse-percussion-18-v-42-nm-2-batteries-18v-2ah-bl1820g-chargeur-74-pi-ces-hp488daex1/0088381734912_CAFR.prd) (1 400 tr/min),
  vues dans des résultats de recherche.
- Moteur : aucune fiche 12 V trouvée. Le couple est calculé à partir de la puissance et du régime.
- Prix : liens dans la [liste d'achats](liste-achats.md).
