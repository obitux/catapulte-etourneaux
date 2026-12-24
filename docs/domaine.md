# Modèle du domaine

## Vocabulaire

Les mêmes mots partout : documents, plans et code.

| Terme | Définition |
|---|---|
| Épouvantail | l'objet mobile, en tissu sombre avec rubans |
| Guide | le pataras, sur lequel coulissent les mousquetons |
| Boucle | le bout sans fin tendu entre les deux poulies |
| Brin porteur | le brin auquel l'épouvantail est attaché |
| Brin libre | l'autre brin, qui file en sens inverse |
| Drisse porteuse | la drisse libre qui tient la poulie haute, immobile en service |
| Poulie haute | la poulie de renvoi, près de la tête de mât |
| Poulie motrice | la poulie entraînée par le moteur, sur le pont |
| Tendeur | le sandow entre la poulie motrice et la cadène, qui garde la boucle tendue |
| Attente | la position basse, moteur arrêté |
| Passage | une montée suivie d'une descente |
| Salve | plusieurs passages à la suite |
| Retour lent | la descente à vitesse réduite qui retrouve la position basse |

## Contextes

```mermaid
flowchart LR
  D[Détection<br/>à choisir] -->|arrivée, départ| P[Pilotage]
  P -->|lancer, arrêter| B[Boucle et passages]
  B -->|état, défaut| P
  S[Sécurité] -->|autorise ou bloque| B
```

## États

```mermaid
stateDiagram-v2
  [*] --> RetourLent
  RetourLent --> Attente : contact bas
  Attente --> Montée : lancer
  Montée --> Descente : arrêt haut
  Descente --> Montée : salve non finie
  Descente --> Attente : salve finie, contact bas
  Montée --> Défaut : effort, durée ou patinage
  Descente --> Défaut : effort, durée ou patinage
  RetourLent --> Défaut : effort ou durée
  Défaut --> RetourLent : intervention humaine
```

## Règles à ne jamais enfreindre

1. Pas de mouvement si l'arrêt d'urgence est enfoncé ou le capot ouvert.
2. Pas de départ rapide si l'épouvantail n'est pas confirmé en position basse.
3. Tout effort, durée ou patinage anormal arrête le moteur.
4. Après une coupure de courant, rien ne repart vite : d'abord un retour lent.
5. Le bout doit patiner avant que l'effort n'abîme quelque chose : on ne tend pas la boucle plus que prévu.
6. Le système est coupé en navigation, par vent fort ou pendant une intervention.

## Pistes de détection

Rien n'est choisi. Le pilotage attend seulement deux événements, `arrivee` et `depart`,
quelle que soit la façon de les produire.

| Piste | Intérêt | À vérifier |
|---|---|---|
| Son : micro et reconnaissance des cris | couvre tout le gréement, rien à fixer au mât | bruit du port et du vent, oiseaux silencieux, étourneaux des bateaux voisins |
| Image : caméra sur le pont, tournée vers le mât | voit où les oiseaux se posent et s'ils partent | contre-jour, pluie, vie privée des voisins |
| Capteur de mouvement ou radar | simple | portée jusqu'à la tête de mât, fausses alertes dues au gréement qui bouge |
| Vibration du pataras, capteur en bas | rien en hauteur | signal sans doute faible devant le vent et les vagues |
| Minuterie, sans détection | très simple | passages inutiles, accoutumance |

Quelle que soit la piste :

- **Rien d'électrique dans le gréement**, comme pour le reste du système.
- **Le départ compte autant que l'arrivée** : si les oiseaux restent après la première salve, c'est au
  pilotage d'en décider une autre.
- **Le prototype doit fonctionner sans détection**, avec un bouton.
