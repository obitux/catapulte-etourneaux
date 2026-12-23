# Modèle du domaine

## Vocabulaire

Les mêmes mots partout : documents, plans et code.

| Terme | Définition |
|---|---|
| Épouvantail | l'objet propulsé, en tissu sombre avec rubans |
| Guide | le pataras, sur lequel coulissent les mousquetons |
| Drisse porteuse | la drisse libre qui tient le haut du sandow, immobile en service |
| Sandow | l'élastique qui propulse l'épouvantail |
| Verrou | la pièce qui retient l'épouvantail en bas |
| Bout de rappel | le bout fin entre l'épouvantail et le treuil ; limite aussi la course |
| Danseur | la poulie retenue par un sandow, qui amortit l'arrêt et indique si le bout est tendu |
| Extracteur | les galets qui poussent le mou hors du treuil |
| Mou | la longueur de bout de rappel libérée avant le tir |
| Armer | tirer l'épouvantail au verrou, puis donner le mou |
| Tirer | ouvrir le verrou |
| Goupille | sécurité mécanique qui empêche le tir |
| Désarmer | relâcher la tension lentement, au treuil, sans tir |

## Contextes

```mermaid
flowchart LR
  D[Détection<br/>à choisir] -->|arrivée, départ| P[Pilotage]
  P -->|armer, tirer, désarmer| T[Tir et réarmement]
  T -->|état, défaut| P
  S[Sécurité] -->|autorise ou bloque| T
```

## États

```mermaid
stateDiagram-v2
  [*] --> Repos
  Repos --> Retour : armer
  Retour --> Verrouillé : contact du verrou
  Verrouillé --> Armé : mou donné
  Armé --> Repos : tir
  Armé --> Désarmement : désarmer
  Verrouillé --> Désarmement : désarmer
  Désarmement --> Repos : tension relâchée
  Retour --> Défaut : effort ou durée dépassés
  Défaut --> Repos : intervention humaine
```

## Règles à ne jamais enfreindre

1. Pas de tir si la goupille est en place ou l'arrêt enfoncé.
2. Pas de tir si le mou n'est pas entièrement donné.
3. Le treuil ne donne du mou que si le verrou est confirmé fermé.
4. Tout effort ou durée anormale du treuil arrête le cycle.
5. Une coupure de courant laisse le verrou fermé.
6. Pour désarmer, le treuil reprend d'abord tout le mou, puis la charge, avant d'ouvrir le verrou.
7. On ne laisse pas le système armé en navigation, par vent fort ou pendant une intervention.

## Pistes de détection

Rien n'est choisi. Le pilotage attend seulement deux événements, `arrivee` et `depart`,
quelle que soit la façon de les produire.

| Piste | Intérêt | À vérifier |
|---|---|---|
| Son : micro et reconnaissance des cris | couvre tout le gréement, rien à fixer au mât | bruit du port et du vent, oiseaux silencieux, étourneaux des bateaux voisins |
| Image : caméra sur le pont, tournée vers le mât | voit où les oiseaux se posent et s'ils partent | contre-jour, pluie, vie privée des voisins |
| Capteur de mouvement ou radar | simple | portée jusqu'à la tête de mât, fausses alertes dues au gréement qui bouge |
| Vibration du pataras, capteur en bas | rien en hauteur | signal sans doute faible devant le vent et les vagues |
| Minuterie, sans détection | très simple | tirs inutiles, accoutumance |

Quelle que soit la piste :

- **Rien d'électrique dans le gréement**, comme pour le reste du système.
- **Le départ compte autant que l'arrivée** : si les oiseaux restent après le premier tir, c'est au
  pilotage de décider d'un nouveau tir.
- **Le prototype doit fonctionner sans détection**, avec un bouton.
