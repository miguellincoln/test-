# Storyboard — séries de Fourier

Référence de travail pour les prochaines discussions. Cette version est calée sur le SRT fourni et remplace l’estimation précédente. Durée totale : **5 min 05 s** (dernier timecode : **5:04,8**).

## Conventions de réalisation

- Timeline à **30 images/s**, en images entières.
- L’animation illustre la voix au lieu de réécrire les sous-titres.
- Peu de texte à l’écran : formules et labels mathématiques uniquement.
- Indiquer visuellement la longueur, l’angle, la vitesse et le sens de rotation.
- Prévoir des pauses pendant les silences et synchroniser chaque action avec la phrase correspondante.
- Rendre les prototypes en 720p, vérifier la durée et le nombre d’images avec `ffprobe`, puis inspecter les images clés.

## Corrections à appliquer avant animation

- **2:37,7–2:45,8** : regénérer la voix avec : « Très bien. Mais la flèche numéro trois ? Elle tourne, elle. La moyenne va la détruire. Sauf si... on l'arrête. »
- **2:01,2** : utiliser « Un point le parcourt » et non « Imprends le parcours ».
- **0:00,4** : retirer la mention « TurboScribe » des sous-titres.

> Si le passage de 2:37,7–2:45,8 change de durée après regénération, recalculer tous les timecodes suivants avant l’animation.

## 1. Accroche

| Temps | Voix | Animation |
|---|---|---|
| 0:00,0–0:01,6 | Regarde ce point | Un point s’allume, onde de halo |
| 0:01,6–0:05,4 | Il hésite, il tourne | Trajet avec boucle et demi-tour, traînée |
| 0:05,4–0:07,4 | Il sait où il va | La caméra zoome et suit le point |
| 0:07,4–0:09,8 | Personne ne le guide | Cadre vide autour du point |
| 0:09,8–0:11,7 | Bout d'une flèche | La flèche porteuse se dessine |
| 0:11,7–0:15,2 | Puis à une autre | 3 flèches de plus, une par mention, avec dézoom |
| 0:15,2–0:19,2 | Tourner en rond | Les cercles s’allument en cascade |
| 0:19,2–0:22,8 | Que des cercles | Le dessin s’efface, seuls les cercles restent |
| 0:22,8–0:26,2 | Dessiner ça ? | Le tracé complet revient en doré |
| 0:26,2–0:30,6 | Les bons cercles ? | Des cercles de tailles variées flottent, puis « ? » |

## 2. Les flèches

| Temps | Voix | Animation |
|---|---|---|
| 0:30,6–0:32,6 | Une seule flèche | Tout converge en une flèche, grille |
| 0:32,6–0:34,9 | Sa longueur | Elle s'étire puis revient |
| 0:34,9–0:35,8 | Angle de départ | Arc d'angle |
| 0:35,8–0:37,7 | Sa vitesse | Un tour rapide |
| 0:37,7–0:41,2 | Trace un cercle | Le cercle se dessine puis se referme à 0:39,4 |
| 0:41,2–0:44,8 | Une deuxième | La petite flèche glisse au bout de la grande |
| 0:44,8–0:46,2 | Trois fois plus rapide | Compteurs « 1 » et « 3 » |
| 0:46,2–0:49,2 | Deviner la forme ? | Anneau de compte à rebours, puis amorce du tracé |
| 0:49,2–0:51,3 | L'autre sens ? | La forme finie passe en fantôme |
| 0:51,3–0:52,9 | Les boucles se retournent | Nouveau tracé à −3 |
| 0:52,9–0:57,4 | Positive, négative | Deux flèches en sens opposés, signes + et − |
| 0:57,4–1:01,7 | Ptolémée | Terre, orbite, date |
| 1:01,7–1:05,6 | Épicycles | La planète boucle, le mot s'écrit à 1:04,3 |
| 1:05,6–1:08,7 | Coller au ciel | La courbe s'ajuste à des étoiles |
| 1:08,7–1:11,9 | N'importe quel dessin | Les étoiles forment des silhouettes successives |

## 3. Plan complexe

| Temps | Voix | Animation |
|---|---|---|
| 1:11,9–1:15,8 | Une flèche qui tourne | Retour à une flèche seule |
| 1:15,8–1:18,8 | Plan complexe | Axes, puis 3 points numérotés |
| 1:18,8–1:22,2 | Un tour par seconde | Cercle unité, chrono synchronisé |
| 1:22,2–1:25,6 | e^(2πit) | La formule s'écrit terme par terme |
| 1:25,6–1:29,2 | Une instruction | La formule pulse, « au temps t » |
| 1:29,2–1:32,7 | Fraction de tour | Arrêts à 1/4, 1/2, 3/4 |
| 1:32,7–1:38,7 | n tours | n = 1, 2, 3, puis la formule à 1:35,2 |
| 1:38,7–1:44,3 | Nombre complexe c | La flèche grandit, pivote, « c » apparaît |
| 1:44,3–1:47,3 | Les additionner | Flèches bout à bout |
| 1:47,3–1:50,5 | Une seule ligne | La somme s'écrit |
| 1:50,5–1:56,7 | 0, 1, −1, 2, −2 | Une flèche apparaît après chaque nombre préparé |
| 1:56,7–1:59,8 | Les nombres c | Chaque c devient « ? » |

## 4. L'idée clé

| Temps | Voix | Animation |
|---|---|---|
| 1:59,8–2:01,2 | Voici ton dessin | Tracé fermé |
| 2:01,2–2:05,4 | Une seconde | Le point fait un tour, chrono de 0 à 1 |
| 2:05,4–2:09,1 | Des dizaines de flèches | Elles envahissent l'écran |
| 2:09,1–2:10,9 | En isoler une ? | Une loupe balaie |
| 2:10,9–2:15,7 | Celle qui ne tourne pas | Flèche fixe en jaune, « c₀ » à 2:13,9 |
| 2:15,7–2:18,4 | Nombre entier de tours | Compteurs 1, −1, 2 |
| 2:18,4–2:23,4 | La moyenne ? | 12 copies d'une flèche tournante |
| 2:23,4–2:24,2 | Rien | Les copies se referment, « 0 » |
| 2:24,2–2:29,4 | Gauche, droite, haut, bas | Les paires opposées s'annulent une à une |
| 2:29,4–2:33,4 | N'a pas bougé | La fixe survit |
| 2:33,4–2:37,7 | Son centre | Le dessin se contracte vers son centre |
| 2:37,7–2:45,8 | Flèche n° 3 (à regénérer) | Flèche 3 en rouge, elle s'annule, puis gel total |
| 2:45,8–2:49,8 | Comment l'arrêter ? | Gros plan, compteur « 3 tours » |
| 2:49,8–2:52,9 | Tourner tout le dessin | La grille tourne à −3 |
| 2:52,9–2:56,4 | Immobile | La flèche 3 se fige et brille |
| 2:56,4–2:59,7 | Les autres tournent | La flèche c₀ se met à tourner |
| 2:59,7–3:01,5 | La moyenne | Tout s'effondre sauf la 3 |
| 3:01,5–3:04,4 | La formule | L'intégrale s'assemble |
| 3:04,4–3:07,7 | À l'envers, moyenne | Deux accolades successives |
| 3:07,7–3:10,8 | Change n | n défile, la flèche change |

## 5. La machine

| Temps | Voix | Animation |
|---|---|---|
| 3:10,8–3:12,3 | Notre dessin | Retour au portrait |
| 3:12,3–3:14,3 | 3 flèches | Patate, affichée avant le « 3 » |
| 3:14,3–3:16,4 | 11 | Morphing |
| 3:16,4–3:18,4 | 51 | Morphing |
| 3:18,4–3:20,6 | 300 | Morphing et zoom |
| 3:20,6–3:23,2 | Grandes flèches | Elles seules s'allument |
| 3:23,2–3:25,7 | Petites flèches | Zoom sur un détail |
| 3:25,7–3:29,4 | Un carré, des coins | Portrait → carré, les 4 coins pulsent |
| 3:29,4–3:31,4 | Pire ennemi | Un cercle butte contre le carré |
| 3:31,4–3:37,0 | 1, −3, 5, −7, 9 | Une barre à chaque nombre |
| 3:37,0–3:40,6 | Une sur quatre | Les autres s'éteignent |
| 3:40,6–3:45,0 | Quart de tour | Le carré pivote et se superpose |
| 3:45,0–3:48,4 | Symétrie | Seules les barres utiles clignotent |
| 3:48,4–3:51,3 | Coins arrondis | Zoom sur un coin |
| 3:51,3–3:55,5 | Ils s'aiguisent | 5, 17, 101 flèches |
| 3:55,5–3:58,2 | S'en approcher | Zoom continu, petit écart restant |

## 6. Spectre et chute

| Temps | Voix | Animation |
|---|---|---|
| 3:58,2–4:01,5 | Leurs longueurs | Les flèches se redressent |
| 4:01,5–4:08,4 | Quelles vitesses | Barres triées, le crayon s'efface |
| 4:08,4–4:13,1 | Un son | Onde, puis 3 sinusoïdes séparées |
| 4:13,1–4:17,9 | MP3, JPEG | Icônes audio et image |
| 4:17,9–4:22,0 | Moins de place | Les petites barres tombent |
| 4:22,0–4:26,2 | Réseau électrique | Sinusoïde propre |
| 4:26,2–4:29,7 | Appareils | Elle se déforme puis se décompose |
| 4:29,7–4:32,2 | Harmoniques | Harmoniques en rouge |
| 4:32,2–4:38,8 | Ni dessiner, ni musique | Crayon puis note, barrés |
| 4:38,8–4:43,8 | 1807, Fourier | Date, barre chauffée qui diffuse |
| 4:43,8–4:48,9 | Ondes simples | Courbe décomposée en sinusoïdes |
| 4:48,9–4:52,4 | Lagrange | Courbe à angles, « ? » |
| 4:52,4–4:58,1 | Vu juste | Les sinusoïdes s'empilent et l'épousent |
| 4:58,1–5:01,8 | Courbe compliquée | Elle redevient le portrait |
| 5:01,8–5:04,8 | Que des cercles ? | Flèches effacées, fondu au noir |
