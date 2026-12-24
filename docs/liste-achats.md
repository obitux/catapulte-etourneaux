# Liste d'achats et budget

Complète la [spécification](specification.md). Prix TTC relevés ou estimés les 23 et 24 décembre 2026.

## Budget

| Lot | Contenu | Articles | Avec ports et imprévus (+ 25 %) |
|---|---|---|---|
| **A** | essai manuel, sans acheter de moteur | 51 € | **≈ 65 €** |
| **B** | motorisation, départ au bouton | 369 € | **≈ 460 €** |
| **C** | fonctionnement automatique | 111 € | **≈ 140 €** |
| | **Total** | **531 €** | **≈ 665 €** |

**N'acheter que le lot A pour l'instant**, et même d'abord les deux premières lignes : elles suffisent pour l'essai à la
drisse. Les lots B et C n'ont de sens que si les oiseaux fuient.

## Fiabilité des prix

Les prix relevés couvrent environ 43 % du montant ; le reste est estimé. Colonne « Prix » :

- **page** : lu sur la page du vendeur ;
- **recherche** : vu dans un résultat de recherche, page non ouverte ;
- **estimé** : ordre de grandeur, sans source.

## Lot A : essai manuel

Le montage est décrit dans la [spécification](specification.md#montage-de-létape-a).

| Article | Pour | Qté | Total TTC | Prix | Où |
|---|---|---|---|---|---|
| Mousqueton de foc inox 55 mm : 2 pour l'épouvantail, 1 pour la poulie haute | A1, A2 | 3 | 13,68 € | page | [FIPS 453355, 4,56 €](https://accastillage-fips.fr/fr/mousqueton-a-ressort/429-mousqueton-de-foc-en-inox-316.html) |
| Mousse souple (nez et tampon) | A1, A2 | 1 | 3,00 € | estimé | frite de piscine |
| Poulie simple, réa de 29 mm (poulie haute) | A2 | 1 | 19,10 € | recherche | [Harken Bullet, H2R](https://www.h2r-equipements.com/poulie-a-friction-bateau/14548-18781-harken-poulie-bullet-simple.html) |
| Bout polyester tressé 3 mm | A2 | 30 m | 15,00 € | estimé | accastilleur |
| **Total lot A** | | | **50,78 €** | | |

**À récupérer, sans rien acheter :**

- tissu sombre, rubans et une baguette légère pour l'épouvantail ;
- 15 m de bout fin, pour redescendre l'épouvantail pendant l'essai A1 ;
- une visseuse sans fil d'au moins 1 400 tr/min en deuxième vitesse, pour l'essai A2 ;
- une poulie de 70 mm à gorge, sur une tige de 8 mm, à imprimer en 3D ; une bande de chambre à air au fond de la gorge ;
- un bout de 4 à 6 mm pour attacher la visseuse à la cadène.

**Avant de commander**, vérifier les hypothèses H2 à H5 de la
[spécification](specification.md#3-hypothèses-à-vérifier-à-bord) : le diamètre du câble décide des
mousquetons, et un pataras en deux parties arrête tout.

## Lot B : motorisation

| Article | Qté | Total TTC | Prix | Où |
|---|---|---|---|---|
| Moteur à balais 12 V, 150 W, 2 750 tr/min, axe de 8 mm, type MY6812 | 1 | 35,00 € | estimé | pièces de trottinette électrique |
| Poulie motrice Ø 40 mm, moyeu de 8 mm, garniture caoutchouc | 1 | 10,00 € | estimé | impression 3D ou tournage |
| Capteur à effet Hall et aimants (vitesse et position) | 1 lot | 5,00 € | estimé | composants |
| Sandow 8 mm (tendeur) | 2 m | 5,00 € | estimé | accastilleur |
| Platine PEHD 10 mm et visserie inox A4 | 1 lot | 20,00 € | estimé | découpe plastique |
| Capot de poulie et guide-bout | 1 lot | 10,00 € | estimé | impression 3D |
| Manilles et anneau inox | 1 lot | 10,00 € | estimé | accastilleur |
| Mousqueton de foc bronze 50 mm (définitifs) | 3 | 57,15 € | page | [Boatique W72486, 19,05 €](http://www.boatique.fr/accastillage/mousquetons-crochets-inox/mousqueton-de-foc-details-1643.html) |
| Épouvantail définitif : tissu, rubans, jonc de fibre 4 mm | 1 lot | 17,00 € | estimé | mercerie, voilerie |
| Carte ESP32-DevKitC-32E | 1 | 13,45 € | recherche | [Gotronic](https://www.gotronic.fr/cat-cartes-espressif-2023.htm) |
| Pont en H BTS7960 | 1 | 11,95 € | recherche | [Bits & Parts](https://www.bitsandparts.nl/en/Motor-driver-module-BTS7960-H-Bridge-High-Power-43A-p1907082) |
| Convertisseur 12 V → 5 V pour la carte | 1 | 6,00 € | estimé | composants |
| Arrêt d'urgence IP65, 1 NC | 1 | 20,96 € | recherche | [RS 102-714](https://befr.rs-online.com/web/p/emergency-stop-push-buttons/0102714) |
| Relais 12 V 30 A et socle | 1 | 7,00 € | estimé | pièces auto |
| Porte-fusible étanche et fusibles 15 A | 1 | 6,00 € | estimé | pièces auto |
| Microrupteur IP67 : position basse, capot | 2 | 29,86 € | recherche | [RS, 14,93 €](https://fr.rs-online.com/web/p/microrupteurs/6866932P) |
| Coffret étanche ABS, environ 250 × 200 × 120 mm | 1 | 30,00 € | estimé | matériel électrique |
| Presse-étoupes, connecteurs étanches, câble souple étamé | 1 lot | 35,00 € | estimé | accastilleur |
| Bouton de départ, voyant et buzzer étanches | 1 lot | 15,00 € | estimé | composants |
| Peson à bagages numérique | 1 | 10,00 € | estimé | supermarché |
| Visserie, sangles | 1 lot | 15,00 € | estimé | bricolage |
| **Total lot B** | | **369,37 €** | | |

Le même moteur existe en 24 V, et les fiches trouvées en ligne sont surtout celles du 24 V : vérifier **12 V** et
**2 750 tr/min** à la commande.

## Lot C : automatisation

| Article | Qté | Total TTC | Prix | Où |
|---|---|---|---|---|
| Anémomètre 0-5 V MET0170 | 1 | 64,50 € | recherche | [Gotronic](https://gotronic.fr/download-product-page/37641) |
| Contact magnétique de descente | 1 | 6,00 € | estimé | composants |
| Pont diviseur, câble et connecteurs | 1 lot | 10,00 € | estimé | composants |
| Housse anti-UV du poste bas | 1 | 15,00 € | estimé | chute de taud |
| Bout de rechange, 3 mm | 30 m | 15,00 € | estimé | même référence que le lot A |
| **Total lot C** | | **110,50 €** | | |

**Le matériel de détection n'est pas compris** : il dépend de la
[piste choisie](domaine.md#pistes-de-détection).

## Déjà à bord ou à récupérer

- Une drisse libre au port.
- Le 12 V du bord.
- Un réseau Wi-Fi qui atteint le cockpit.
- Outils : perceuse, fer à souder, multimètre, accès à une imprimante 3D pour les poulies.

## Options

| Option | Coût estimé | Quand |
|---|---|---|
| Caméra pour filmer les passages et les oiseaux | 0 à 35 € | dès l'essai manuel ; un téléphone suffit |
| Poulie haute à billes, réa de 40 mm ou plus | 25 à 40 € | si la petite poulie chauffe, use le bout ou laisse les brins se toucher |
| Mousquetons bronze d'avance | 57 € | si les mousquetons s'usent vite |

## Pièces d'usure

| Pièce | Remplacement prévu | Coût |
|---|---|---|
| Bout sans fin, 30 m | chaque saison, ou à la première gaine abîmée | ≈ 15 € |
| Garniture de la poulie motrice | dès que le bout patine par temps sec | quelques euros |
| Mousquetons bronze | selon l'usure constatée | 19 € pièce |
