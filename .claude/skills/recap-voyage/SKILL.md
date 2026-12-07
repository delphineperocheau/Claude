---
name: recap-voyage
description: Faire la vidéo récap d'un voyage (WeRoad ou autre) à partir des photos et vidéos du groupe : récupération de l'album (Google Photos, Drive, PhotoCircle, dossier d'ordinateur), tri chronologique, sélection des moments forts, étiquettes de lieu, charte de marque, musique calée sur le tempo, versions longue et courte en MP4 vertical. À déclencher dès que Delphine demande un récap, un souvenir, un best-of ou une vidéo de voyage, même sans le mot « récap ».
---

# Récap de voyage

Méthode éprouvée sur deux montages du voyage WeRoad Far West 360° (mars-avril 2026) :
- `montage/weroad-far-west/recap/` : **sélection** des plus beaux moments sur une musique générée (73 s, puis 76 s).
- `montage/weroad-far-west-2/recap/` : **tous les médias** sur un MP3 fourni, coupes sur les temps (2 min 54, puis 2 min 05).

Partir du projet le plus proche et copier ses `scripts/` (`shots.py`, `prep_media.py`, `build_index.py`, plus `music.py` ou `plan.py`). Ne pas réécrire de zéro. Les outils communs sont dans `.claude/skills/montage-video/scripts/` ; les règles HyperFrames (GSAP local, lint, rendu, envoi) sont dans le skill `montage-video`, à appliquer telles quelles.

## 0. Préparer l'environnement

```bash
python3 -m pip install -q numpy pillow pillow-heif   # le conteneur peut repartir de zéro
npx hyperframes doctor                               # Chrome et FFmpeg OK
```

## 1. Récupérer les médias

Dossier projet : `montage/<voyage>/` avec `rushes/` (ignoré par git).

| Source | Ce qui marche |
| --- | --- |
| **Album Google Photos partagé** (recommandé) | `python3 .claude/skills/montage-video/scripts/photos_download.py <lien> rushes/` : album complet (pagination au-delà de 300, testé sur 704), photos et vidéos en pleine qualité, `manifest.json` avec l'horodatage UTC de chaque média. |
| **Dossier Google Drive partagé par lien** | Lister avec le connecteur Drive (`search_files`, `parentId = '<id>'`), puis `.claude/skills/montage-video/scripts/drive_download.sh rushes < ids.txt` (lignes `<id> <nom>`). Un fichier PRIVÉ = dossier non partagé par lien. |
| **PhotoCircle** (`join.photocircleapp.com/<code>`) | Le lien d'invitation ne donne que le titre, le nombre de membres et de médias, et **10 photos en aperçu** (`photo-download.photocircleapp.com/<uuid>.full.jpg` pour la pleine taille). Le reste exige l'application et un compte : ne pas chercher d'autre accès. Demander à Delphine d'enregistrer l'album sur son téléphone depuis l'app, puis de le mettre dans un album Google Photos partagé par lien. |
| **Dossier sur l'ordinateur de Delphine** | `list_computer_folders`, puis `request_computer_folder`. Le dossier doit être ajouté dans l'app Claude de cet ordinateur (Réglages, Claude Code, Remote Control). **Un téléphone ne peut pas servir de dossier.** |
| Fichiers joints dans la conversation | Possible pour quelques fichiers, pas pour un album entier. |

Photos HEIC : `pillow_heif.register_heif_opener()`. Les « vidéos » de 2 à 3 s sont des photos animées (Motion Photos) : de bons plans vivants.

## 2. Brief (une seule question groupée, seulement ce qui manque)

- **Objectif et public** : souvenir pour le groupe (partage privé) ou publication publique (compte de Delphine, page d'un client) ? Ça change la règle des droits (section 7).
- **Nom, dates, lieux** du voyage (titre d'intro et écran de fin). Les reprendre du titre de l'album quand il les donne.
- **Charte** : WeRoad par défaut pour un voyage WeRoad (section 5), sinon couleurs de Delphine ou neutre.
- **Musique** : MP3 fourni (libre de droits) ou musique générée.
- **Durée** : défaut 60 à 80 s pour une sélection. « Tout au maximum » = tous les médias sur la durée du MP3.
- **À exclure** : par défaut, assiettes, boutiques, panneaux, photos floues ou en double, sauf si c'est drôle.

Consigner dans `montage/<voyage>/BRIEF.md`.

## 3. Trier et choisir

1. **Ordre chronologique** : horodatage de `manifest.json` pour Google Photos (plus fiable que l'EXIF). Pour un Drive, l'EXIF des photos ; les vidéos exportées portent la date d'export, pas de prise de vue : les placer à côté des photos de la même scène.
2. **Planches de 40 vignettes numérotées**, lues une par une. Repérer les étapes du voyage (changement de décor) pour les étiquettes de lieu.
3. **Sélection** (variante sélection) : paysages forts, moments de groupe, selfies souriants, une ou deux scènes drôles. Garder l'équilibre entre les étapes. Viser 1,5 à 2,5 s par plan.
4. **Un moment précis dans une longue vidéo** (la baleine de Long Beach) : invisible en vignette. Recadrer des zones à pleine résolution sur plusieurs instants (`crop=640:300:x:y`), les assembler en grille, puis zoomer dans le plan final avec l'option `crop` de `shots.py`.
5. **L'ouverture** : le plan le plus fort du voyage porte le titre, pas une photo d'aéroport. Le logo va à la fin.

## 4. Musique et rythme

- **Musique générée** : `python3 .claude/skills/montage-video/scripts/music_pop.py <durée> assets/musique.wav` (120 BPM, intro 4 s, outro 4,5 s). Durées des plans en multiples de 0,5 s.
- **MP3 fourni** : mesurer le tempo et la phase avec `python3 .claude/skills/recap-voyage/scripts/tempo.py assets/musique.mp3` (BPM, premier temps, débuts de phrase tous les 32 temps). Reporter `BPM`, `PHASE` dans `shots.py`, choisir `END_START_BEAT` sur un début de phrase et couper la musique en fin de phrase avec un fondu de 3 s. `plan.py` donne à chaque plan un nombre entier de temps : les coupes tombent sur la musique.
- Un MP3 fourni n'est jamais commité (droits, poids) : l'ajouter au `.gitignore` du projet.

## 5. Mise en forme

- Photos portrait : zoom lent. Photos paysage : panoramique horizontal (redimensionnées à 2000 px de haut). Vidéos paysage : fond flouté + image entière, jamais recadrées. Capture de story : option `crop` pour retirer l'interface.
- Étiquette de lieu en pastille à chaque nouvelle étape, balayage couleur au changement de lieu, logo discret en filigrane.
- Intro : titre + dates sur le premier plan. Écran de fin : logo, titre, dates, un mot de fin court (« Merci la team. »).
- **Charte WeRoad** : corail `#FF4758`, encre `#171717`, crème `#FFF9EB`, Montserrat 900. Logo : `montage/weroad-far-west-2/recap/assets/weroad-logo.svg` (« We » corail, « Road » passé en blanc sur image).
- Autre marque : échantillonner les couleurs du logo avec PIL ; polices sûres listées dans `montage-video`.

## 6. Versions longue et courte

- La version « tout » dure ce que dure la musique. Pour **raccourcir sans perdre de médias** : réduire d'abord les vidéos (jusqu'à 4 temps), puis les photos (jusqu'à 3 temps), et finir sur une fin de phrase plus tôt (`END_START_BEAT`, `MUSIC_END`). Exemple : 2 min 54 → 2 min 05, les 71 médias gardés.
- Pour aller encore plus court, retirer les doublons (deux photos de la même scène) en le disant.
- Envoi : limite de 30 Mo. Réencoder en débit fixe selon la durée (2 800 k pour 73 s, 1 600 k pour 125 s, 1 150 k pour 174 s). Garder le rendu HQ dans `renders/` et proposer de le déposer sur un Drive partagé en écriture.

## 7. Droits avant de livrer

- **Partage privé au groupe** : pas de démarche, ce sont leurs propres photos.
- **Publication publique** (réseaux de Delphine, page WeRoad) : les membres du groupe reconnaissables doivent être d'accord. Le signaler, et proposer une version paysages et dos tournés si besoin.
- Musique : MP3 fourni comme libre de droits, ou musique générée. Jamais un morceau commercial trouvé en ligne.
- Logo d'une marque (WeRoad) : utilisable pour un souvenir partagé au groupe. Pour une publication, rappeler que ce n'est pas une vidéo officielle de la marque.

## 8. Livrer

- `npx hyperframes check` à 0 erreur, planche de captures aux moments clés regardée, rendu, version légère, envoi avec `SendUserFile`.
- Commit + push des scripts et assets légers (jamais `rushes/`, `media/`, `renders/`, les `.mp4` ni le MP3 fourni).
- Message en français, style de Delphine : durée, nombre de médias gardés, déroulé par étape en quelques lignes, choix à valider (exclusions, moment mis en avant), points de droits ouverts, rappel de repasser l'album ou le dossier en privé.
