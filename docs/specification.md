# Spécification du système, version 1

- **Date** : 23 décembre 2026
- **Statut** : proposition, à valider par Kevin
- **Base** : [décision 0001](decisions/0001-catapulte-a-sandow.md), vocabulaire et règles du
  [modèle du domaine](domaine.md)

> **Rien n'est mesuré.** Les cotes viennent de fiches du Melody et les performances d'un calcul.
> Les choix marqués **(proposé)** ont été faits en rédigeant et restent à confirmer.

## 1. En bref

Un épouvantail de 350 g part du bas du pataras et monte de 11 m en une seconde environ, tiré par
un sandow. Un treuil le ramène et le réarme en 2 min 30.

![Vue d'ensemble à l'échelle](schemas/vue-ensemble.svg)

| Grandeur | Valeur retenue |
|---|---|
| Course | 11,2 m |
| Sandow | 5 mm, 6,1 m au repos, 12,2 m tendu |
| Tension au verrou | 20 à 33 N (2 à 3,4 kg) |
| Vitesse maximale | 10 à 15 m/s |
| Énergie stockée | 61 à 101 J |
| Temps de réarmement | ≈ 2 min 30 |
| Alimentation | 12 V du bord, moins de 4 Ah par jour |
| Budget | ≈ 50 € pour l'essai manuel, ≈ 920 € au total, hors détection ([détail](liste-achats.md)) |

**Trois points à retenir :**

1. **Le sandow doit faire 5 mm.** Les 3 à 4 mm envisagés ne donnent que 7 à 20 N, et
   l'épouvantail s'arrêterait en route.
2. **Le mou est la partie la plus incertaine.** Un treuil ne sait pas pousser un bout : il faut un
   extracteur, à essayer sur table avant le bateau.
3. **Un oiseau posé sur le pataras peut être touché.** Le nez en mousse réduit le choc sans
   supprimer le risque.

## 2. Périmètre

**Inclus** : le mécanisme, le poste bas, la commande, la sécurité, le raccordement à la détection.

**Exclus** : la détection elle-même ([pistes](domaine.md#pistes-de-détection)), les cris de détresse, l'usage en navigation, la boucle
motorisée (solution de repli).

### Étapes

| Étape | Contenu | On passe à la suite si |
|---|---|---|
| **A. Essai manuel** | matériel minimum : nœud largable, tir à la ficelle, réarmement à la main | les critères de la décision 0001 sont remplis |
| **B. Motorisation** | poste bas, treuil, verrou commandé, bouton | 50 cycles sur table puis 20 à bord, sans intervention |
| **C. Automatisation** | détection, vent, présence à bord | deux semaines de marche surveillée |

L'essai A doit se faire **cet hiver, tant que les étourneaux sont là**.

### Montage de l'étape A

Une seule question : **les oiseaux fuient-ils, haubans compris ?** Le poste bas de la
[partie 6](#6-mécanique) n'est donc pas construit, et rien n'est acheté pour la suite.

| Fonction | Étape A | Étape B |
|---|---|---|
| Verrou | boucle de l'épouvantail retenue à 1,5 m par un bout frappé sur la cadène, avec un nœud largable | loquet inox sur platine |
| Tir | ficelle de 5 m, tirée depuis la descente | servo |
| Sécurité | second bout, de la cadène à la boucle de l'épouvantail | goupille |
| Réarmement | à la main, 2 à 3,4 kg à tirer | treuil |
| Mou | rangé à la main dans un seau | extracteur |
| Arrêt en haut | bout de rappel frappé sur la cadène par une boucle de 50 cm en sandow de 5 mm, puis tampon | danseur, puis tampon |
| Chariot haut | mousqueton, boucle de cordage et tampon de mousse | anneau et émerillon inox |

**Pour chaque tir**

1. Tirer le bout de rappel jusqu'à ce que l'épouvantail arrive à la retenue.
2. Attacher le bout de sécurité, puis faire le nœud largable.
3. Ranger le mou dans le seau, sans boucle qui traîne. Ne rien garder autour de la main ou du pied.
4. Dégager la zone, puis retirer la sécurité en restant sur le côté, jamais au-dessus de l'épouvantail.
5. Reculer jusqu'à la descente, se cacher et attendre les oiseaux.
6. Tirer la ficelle.

Se cacher compte : si les oiseaux partent parce qu'ils voient quelqu'un, l'essai ne prouve rien.
Quelqu'un reste à bord tant que le système est armé, 2 h au plus. Pour désarmer sans tirer :
sécurité attachée, reprendre le mou, tenir la charge au bout de rappel, défaire le nœud puis la
sécurité, et laisser remonter doucement.

**Test témoin, sans sandow.** L'épouvantail est accroché directement à la drisse et hissé à la main,
le plus vite possible, le bout de rappel servant à le redescendre. S'il fait fuir les oiseaux aussi bien
que la catapulte, la boucle motorisée suffit. S'il échoue, cela n'écarte que la boucle lente : à la
main, on n'atteint pas les 5 m/s de la boucle rapide.

## 3. Hypothèses à vérifier à bord

| N° | Hypothèse | Comment vérifier | Si c'est faux |
|---|---|---|---|
| H1 | pataras de 15,1 m, pied à 5,2 m du mât : **valeur retenue par Kevin** | à l'installation, tension au seau d'eau ou au peson | régler la hauteur du chariot haut avec la drisse |
| H2 | câble de 6 à 7 mm | pied à coulisse | changer de mousquetons |
| H3 | **pataras d'une seule pièce** : ni patte d'oie, ni isolateur, ni antenne | jumelles | **bloquant** : course réduite ou autre guide |
| H4 | une drisse libre sort près du pataras en tête de mât | hisser un poids témoin | utiliser la balancine |
| H5 | rien ne dépasse à moins de 1 m du haut du pataras | photo au zoom | abaisser la butée |
| H6 | bôme, taud et panneaux n'approchent pas le pataras de moins de 0,6 m | mètre | réduire ou réorienter l'épouvantail |
| H7 | le ridoir ou le tendeur du pataras finit sous 1,2 m | mètre | remonter le verrou |

La hauteur du mât (cote I, 14,17 m) et la cote J (4,51 m) viennent de
[Wikipedia](https://en.wikipedia.org/wiki/Melody_34) et concordent avec
[boat-specs](https://www.boat-specs.com/jeanneau/melody-deep-draft) (14,15 m et 4,5 m). Aucune source ne
donne la longueur du pataras : 15,1 m est calculé en plaçant son pied à 5,2 m du mât.

Un écart de quelques dizaines de centimètres se rattrape sans recouper le sandow. Pataras plus long : on
hisse le chariot moins haut. Plus court : le sandow est un peu moins tendu (92 % au lieu de 100 % pour 14,6 m).

## 4. Exigences

| N° | Exigence | Vérification |
|---|---|---|
| E1 | L'épouvantail parcourt au moins 8,5 m, dont 3 m en moins de 0,6 s | vidéo au ralenti, repères sur le pataras |
| E2 | Il s'arrête à 1 m au moins sous le chariot haut | 10 tirs, sandow neuf |
| E3 | Le réarmement est automatique et dure moins de 3 min | chronomètre, 20 cycles |
| E4 | Rien d'électrique au-dessus du poste bas | inspection |
| E5 | Installation et dépose sans monter au mât, en moins de 15 min | essai chronométré |
| E6 | Aucun effort de plus de 150 N sur le pataras | fusible et limite de courant, peson |
| E7 | Une coupure de courant ne provoque aucun tir | couper le 12 V à chaque état |
| E8 | Toutes les [règles de sécurité](domaine.md#règles-à-ne-jamais-enfreindre) sont respectées | essai de chaque règle, une par une |
| E9 | Le système fonctionne au bouton, sans la détection | essai Wi-Fi coupé |
| E10 | Aucun oiseau touché | vidéo des 30 premiers tirs avec oiseaux |
| E11 | Le poste bas résiste à la pluie et aux embruns | jet d'eau, puis ouverture du coffret |

## 5. Dimensionnement

Calcul fait par [`outils/dimensionnement.py`](../outils/dimensionnement.py), à relancer avec les
cotes mesurées :

```bash
python3 outils/dimensionnement.py --pataras 14.6
```

Il compte 20 % de pertes dans le sandow, 1 N de frottement et la traînée de l'air. Il ignore le vent et
le frottement du bout de rappel dans les poulies.

### Choix du sandow

Forces à 100 % d'allongement tirées de la fiche Marlow MA-DA-014. Le fabricant donne une
fourchette large, d'où deux lignes par diamètre.

| Sandow | Tension | Énergie | Vitesse max | Résultat |
|---|---|---|---|---|
| 1 × 4 mm | 13 N | 40 J | 6,7 m/s | s'arrête à 6,4 m |
| | 20 N | 61 J | 10,5 m/s | s'arrête à 9,0 m |
| **1 × 5 mm** | 20 N | 61 J | 10,1 m/s | s'arrête à 8,7 m |
| | 33 N | 101 J | 15,0 m/s | butée en 1,1 s, à 6,1 m/s |
| 2 × 4 mm | 26 N | 79 J | 12,4 m/s | s'arrête à 10,5 m |
| | 40 N | 122 J | 16,9 m/s | butée en 0,9 s, à 9,0 m/s |

![Tir simulé](schemas/profil-tir.svg)

**Retenu : 1 × 5 mm.** S'il est trop faible au peson, passer à 2 × 4 mm. Ne pas dépasser 100 %
d'allongement, la valeur nominale du fabricant.

### Treuil

| Grandeur | Calcul | Valeur |
|---|---|---|
| Couple utile, sandow à 33 N | (33 − 3,2 + 1) N × 31 mm | 0,95 N·m, soit 9,7 kgf·cm |
| Couple conseillé du moteur | fiche NFP, 1280, 212:1 | 10 kgf·cm (30 en pointe) |
| Descente du repos au verrou | 5,5 m à 0,09 m/s | ≈ 60 s |
| Don du mou | 11,2 m à 0,12 m/s | ≈ 90 s |

Le moteur est juste au couple conseillé, mais seulement en fin de descente. La marge se vérifie sur
table, frottement des poulies compris.

### Arrêt en haut

Il reste environ 7 J à absorber, jusqu'à 14 J avec 2 × 4 mm ou si l'air freine moins que prévu. Une boucle de sandow de 8 mm, sur 30 cm
de course de poulie, absorbe ces 14 J : le bout file alors de 0,6 m de plus, moins que la garde de 1 m.

## 6. Mécanique

### Épouvantail et chariot haut

![Chariot haut et épouvantail](schemas/epouvantail.svg)

| Élément | Spécification |
|---|---|
| Épouvantail | triangle de tissu sombre de 0,5 m sur jonc de fibre, rubans légers, **350 g au plus** tout compris |
| Guidage | deux mousquetons de foc en **bronze**, plus tendre que l'inox : c'est le mousqueton qui s'use, pas le pataras **(proposé)** |
| Nez | mousse souple, 5 cm au moins, devant le premier mousqueton |
| Étrier | rond inox de 5 mm, seule pièce saisie par le verrou |
| Fusible | brin de nylon d'environ 120 N entre l'épouvantail et le bout de rappel |
| Chariot haut | anneau inox, mousqueton, émerillon et tampon de mousse, hissé par la drisse porteuse |

Le tampon du chariot haut est la deuxième butée, si le fusible ou le bout de rappel casse.

### Poste bas

À partir de l'étape B. L'étape A s'en passe : voir son [montage](#montage-de-létape-a).

![Poste bas](schemas/poste-bas.svg)

| Élément | Spécification |
|---|---|
| Platine | PEHD 10 mm, centrée sur le pataras par des demi-colliers souples. L'effort passe par une **retenue vers la cadène**, pas par serrage du câble |
| Verrou | loquet rotatif inox : se ferme seul sur l'étrier, tenu fermé par ressort, tenue d'au moins 300 N, fermeture sous 50 N |
| Commande du verrou | servo dans le coffret, câble sous gaine jusqu'au levier |
| Goupille | bille inox, bloque le levier, flamme rouge « RETIRER AVANT TIR » |
| Bout de rappel | Dyneema gainée de 2 mm, 20 m |
| Danseur | poulie retenue par la boucle de sandow de 8 mm. Il amortit l'arrêt et indique si le bout est tendu |
| Tambour | Ø 62 mm × 80 mm, deux couches au plus, vis sans fin autobloquante |
| Seau | reçoit 11,2 m de bout, fond percé |

**Extracteur (proposé).** Deux galets pincent le bout. En don de mou, une courroie les entraîne 20 % plus
vite que le tambour : ils gardent le bout tendu sur le tambour et le poussent vers le seau. À la
rentrée, une roue libre les laisse tourner sans effort. **C'est la première pièce à prototyper.** Si elle
échoue, essayer un tambour débrayable avant de passer à la boucle motorisée.

## 7. Électricité et commande

```mermaid
flowchart LR
  B[12 V du bord] --> F[Fusible 7,5 A]
  F --> R[Relais de puissance]
  F --> C[Convertisseur 5 V]
  C --> E[ESP32]
  AU[Arrêt d'urgence] -->|coupe la bobine| R
  R --> H[Pont en H] --> M[Moteur du treuil]
  R --> V6[Convertisseur 6 V] --> S[Servo du verrou]
  E --> H
  E --> S
  M -->|encodeur, courant| E
  K[Contacts : verrou, goupille, danseur] --> E
  X[Bouton, vent, descente] --> E
  E --> L[Voyant et buzzer]
```

- L'arrêt d'urgence coupe le moteur **et** le servo par câblage, sans passer par le programme.
- Un contact débranché se lit comme « tir interdit ».
- Consommation estimée : 2 Ah par jour en veille, plus 1,3 Ah pour 20 cycles.

### Cycle

Les états sont ceux du [modèle du domaine](domaine.md#états). Trois précisions :

| Moment | Action | Fin de l'action |
|---|---|---|
| Retour | le treuil tire, courant surveillé | contact du verrou fermé ; défaut après 100 s ou 2,5 A |
| Don du mou | le treuil déroule 11,2 m, compté à l'encodeur | longueur atteinte **et** danseur relâché |
| Après le tir | attendre 5 s, puis **reprendre le mou (proposé)**, pour ne pas laisser le bout battre au vent | danseur tendu |

### Quand tirer

```mermaid
sequenceDiagram
  participant D as Détection (à choisir)
  participant P as Pilotage (ESP32)
  participant T as Tir et réarmement
  Note over T: Armé
  D->>P: arrivee
  P->>T: tirer
  T->>T: réarmement, 2 min 30
  alt départ reçu
    D->>P: depart
    Note over P: fin de la visite
  else toujours là
    P->>T: tirer à nouveau (3 tirs au plus)
  end
```

Le réarmement dure 150 s. La détection doit annoncer un départ en moins de temps que cela, pour qu'on sache
au moment de retirer si les oiseaux sont partis.

| Réglage (proposé) | Valeur |
|---|---|
| Tirs par visite | 3 |
| Tirs par jour | 20 |
| Plage horaire | du lever au coucher du soleil |
| Vent maximal, mesuré au pont | 8 m/s, puis désarmement |
| Durée armée continue | 2 h, puis désarmement et réarmement |

### Raccordement

L'ESP32 reçoit les événements en HTTP sur le réseau local, protégé par un jeton. N'importe quelle détection
peut donc s'y brancher : il lui suffit d'envoyer une requête à l'arrivée et une au départ.

| Appel | Rôle |
|---|---|
| `POST /evenement` | arrivée ou départ |
| `POST /armer`, `/tirer`, `/desarmer` | commandes manuelles, soumises aux mêmes sécurités |
| `GET /etat` | état, défaut, nombre de tirs, vent |

Sans réseau, aucun événement n'arrive : le système ne tire plus, et désarme à la fin de la durée armée.

## 8. Sécurité

| Risque | Gravité | Réduction | Ce qui reste |
|---|---|---|---|
| Personne touchée au départ | forte | verrou à 1,5 m, zone de 1 m dégagée, goupille, voyant, tir bloqué si la descente est ouverte | quelqu'un monte à bord pendant que le système est armé : affichette au portillon |
| Fouet du sandow s'il casse | moyenne | gaine contrôlée chaque semaine, 100 % d'allongement au plus, lunettes pendant les essais | rupture sans signe avant-coureur |
| **Oiseau percuté** | forte | nez en mousse, masse de 350 g au plus, vidéo des premiers tirs | **possible**, risque accepté par Kevin : 3 m sont franchis en 0,36 à 0,5 s |
| Doigts pris au treuil ou au verrou | moyenne | capot, limite de courant, arrêt d'urgence à portée | faible |
| Choc en tête de mât | moyenne | bout de rappel, danseur, puis tampon | faible |
| Bout pris dans une hélice ou le gréement voisin | moyenne | reprise du mou, seau, vent limité | rafale pendant un tir |
| Usure du pataras | forte | mousquetons bronze, inspection du câble tous les 50 tirs | à surveiller |
| Oubli avant de naviguer | forte | flamme rouge, dépose dans la liste d'appareillage | erreur humaine |

**Arrêter tout de suite** si un oiseau est touché, si un brin du pataras est marqué, ou si le verrou
s'ouvre sans commande.

**À demander à la capitainerie** avant l'étape C : l'accord pour un dispositif mobile automatique et
le bruit admis. Aucune règle propre aux ports n'a été trouvée. D'autres espèces, dont des espèces
protégées, peuvent aussi se poser là.

## 9. Installation et dépose

Procédure du système motorisé, à partir de l'étape B. Pour l'étape A, seuls les points 3 et 4 s'appliquent,
bout de rappel frappé sur la cadène ; la suite est dans le [montage](#montage-de-létape-a).

**Installer**

1. Goupille en place, 12 V coupé.
2. Fixer la platine sur le pataras et tendre sa retenue vers la cadène.
3. Accrocher le chariot haut, le sandow puis l'épouvantail au pataras, bout de rappel attaché.
4. Hisser le chariot avec la drisse, jusqu'à 0,8 m du haut du pataras (repère sur la drisse).
5. Tirer l'épouvantail au verrou et vérifier la tension au peson.
6. Donner le mou, dégager la zone, retirer la goupille.

**Déposer** : goupille, désarmer, reprendre le mou, amener la drisse. Le bout de rappel ramène tout en
bas, sans monter au mât.

## 10. Plan d'essais

| Ordre | Étape | Essai | Critère |
|---|---|---|---|
| 1 | A | Seau d'eau pendu à 1 m de sandow, rempli litre par litre jusqu'à doubler sa longueur (1 L = 1 kg) | 2 à 3,4 kg, seau compris |
| 2 | A | Nœud largable : 20 largages à la ficelle sous un seau de 4 kg, dont un après 2 h d'attente | aucun raté, aucun glissement |
| 3 | A | Témoin, avec oiseaux : 5 montées à la main à la drisse | noter combien partent, et d'où |
| 4 | A | À bord, sans oiseaux : tirs à 50, 75 puis 100 % d'allongement | E1, E2, rien ne coince |
| 5 | A | **À bord, avec oiseaux : 10 tirs sur plusieurs jours**, en refaisant le témoin certains jours | critères de la décision 0001, E10 |
| 6 | B | Peson : perte de tension après 2 h puis 8 h tendu | moins de 20 % |
| 7 | B | Verrou : 50 ouvertures sous 40 N, puis charge de 300 N | aucun raté, aucune ouverture seule |
| 8 | B | Extracteur sur table : 50 dons de mou, bout sec puis mouillé | aucun emmêlement |
| 9 | B | Cycle motorisé, puis chaque règle de sécurité | E3, E7, E8 |
| 10 | C | Marche automatique surveillée, deux semaines | 95 % de cycles réussis |

À noter pour chaque tir avec oiseaux : heure, vent, nombre d'oiseaux par zone (tête de mât, pataras,
haubans), combien partent, délai de retour. C'est ce qui dira s'ils s'habituent.

**Kevin décide au vu de l'essai 5 si on achète la suite.**

## 11. Décisions de Kevin

**Prises le 23 décembre 2026**

- Le risque de toucher un oiseau posé sur le pataras est accepté. Le nez en mousse et la vidéo des
  premiers tirs restent obligatoires.
- Le système peut tirer quand quelqu'un est à bord, si la descente est fermée.
- La longueur de 15,1 m sert de base pour le pataras.

**Reportée après l'essai manuel** : la durée sans oiseaux qui justifie de motoriser. Kevin en jugera
d'après les délais de retour notés à l'essai 5. Aucun seuil n'est fixé d'avance.

## Sources

- Sandow : fiche Marlow MA-DA-014, « Standard shockcord polyester covered ».
- Moteur : [NFP-5840-31ZY-EN](https://microdcmotors.com/product/12v-24v-high-torque-low-speed-dc-motor-with-encoder-self-locking-model-nfp-5840-31zy-en).
- Bateau : [Wikipedia](https://en.wikipedia.org/wiki/Melody_34), [boat-specs](https://www.boat-specs.com/jeanneau/melody-deep-draft).
- Prix : liens dans la [liste d'achats](liste-achats.md).
