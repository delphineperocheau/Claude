# Plans : (index chronologique dans ../work/chrono.json, durée, étiquette lieu ou None, options)
# options photo : fit = image entière sur fond flouté (photos de groupe : personne coupé)
# options vidéo : ss = début (s), crop = recadrage ffmpeg avant mise au format 1080x1920
SHOTS = [
    (432, 4.0, None, {}),                 # lever du soleil sur la baie d'Ha Long (titre)
    (2, 1.5, "Hanoï", {}),                # train street de nuit
    (15, 1.5, None, {}),
    (24, 2.0, None, {}),                  # le train passe (vidéo)
    (64, 1.5, "Mai Châu", {}),            # vélo
    (89, 1.5, None, {}),
    (109, 1.5, None, {}),                 # danse (vidéo)
    (130, 1.5, None, {}),
    (162, 1.5, None, {}),                 # drapeau et rizières
    (178, 2.0, None, {'fit': True}),                 # groupe dans la piscine
    (191, 1.5, "Ninh Bình", {}),          # lever du soleil
    (296, 1.5, None, {}),                 # barque
    (332, 2.0, None, {}),                 # anniversaire (vidéo)
    (363, 1.5, None, {}),                 # vue de Hang Múa
    (364, 1.5, None, {}),
    (403, 1.5, "Baie d'Ha Long", {}),
    (413, 1.5, None, {}),
    (429, 1.5, None, {}),                 # arc-en-ciel
    (465, 1.5, "Huế", {}),
    (491, 1.5, None, {}),                 # parc aquatique abandonné : le dragon
    (659, 2.0, None, {'fit': True}),      # groupe sur le pont du dragon
    (518, 1.5, "Hội An", {}),
    (567, 1.5, None, {}),                 # bateaux paniers
    (604, 1.5, None, {}),
    (629, 1.5, None, {}),                 # flambée cours de cuisine (vidéo)
    (640, 1.5, None, {}),                 # atelier lanternes
    (680, 1.5, None, {}),
    (694, 1.5, None, {}),                 # bateau lanternes
    (735, 1.5, "Củ Chi", {}),             # tunnels
    (739, 1.5, None, {}),
    (762, 1.5, "Saïgon", {}),             # en scooter
    (766, 2.5, None, {'ss': 1.4}),        # food tour en scooter
    (770, 2.0, None, {'fit': True}),                 # groupe banh mi
    (797, 2.0, None, {'fit': True}),                 # groupe au marché
    (812, 2.0, None, {'ss': 2.8}),        # selfie en scooter
    (813, 2.5, None, {'ss': 13.0}),       # scooter sur le pont illuminé
    (842, 1.5, "Mékong", {}),
    (852, 1.5, None, {}),
    (886, 1.5, None, {}),
    (893, 2.0, "Saïgon", {'fit': True}),             # dîner de groupe
    (914, 1.5, None, {}),
    (953, 2.0, None, {}),                 # pont illuminé
    (808, 2.5, None, {'fit': True}),      # groupe de nuit, en entier
]
END_BG = 808                              # groupe de nuit
END = 4.5
TITLE = ("Vietnam", "360°")
SUB = ("Hanoï · Ha Long · Hội An", "jusqu'au delta du Mékong")
DATES = "19.11 → 04.12.2026"
