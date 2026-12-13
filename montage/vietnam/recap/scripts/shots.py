# Plans : (index chronologique dans ../work/chrono.json, durée, étiquette lieu ou None, options)
# options photo : fit = image entière sur fond flouté (photos de groupe : personne n'est coupé)
# options vidéo : ss = début (s), crop = recadrage ffmpeg avant mise au format 1080x1920,
#   sec = durée voulue (arrondie au temps), son = garder le son d'origine (la musique baisse)
F = {'fit': True}
SHOTS = [
    (432, 4.0, None, {}),                 # lever du soleil sur la baie d'Ha Long (titre)
    (2, 1.5, "Hanoï", {}),                # train street de nuit
    (24, 2.0, None, {}),                  # le train passe (vidéo)
    (33, 1.5, "Mai Châu", {}),            # noix de coco
    (64, 1.0, None, {}),                  # vélo
    (89, 1.0, None, {}),
    (136, 1.0, None, {}),                 # montagnes
    (109, 1.5, None, {}),                 # danse (vidéo)
    (130, 1.0, None, {}),
    (145, 1.0, None, {}),                 # la pipe à eau
    (162, 1.0, None, {}),                 # drapeau et rizières
    (167, 1.0, None, {}),                 # balançoire
    (178, 2.0, None, F),                  # groupe dans la piscine
    (191, 1.5, "Ninh Bình", {}),          # lever du soleil
    (233, 1.0, None, {}),                 # pagode
    (265, 1.0, None, {}),                 # gilets de sauvetage
    (296, 1.0, None, {}),                 # barque
    (332, 2.0, None, {}),                 # anniversaire (vidéo)
    (363, 1.0, None, {}),                 # vue de Hang Múa
    (364, 1.0, None, {}),
    (366, 1.0, None, {}),                 # pagode illuminée
    (403, 1.5, "Baie d'Ha Long", {}),
    (413, 1.0, None, {}),
    (424, 1.0, None, {}),                 # coucher de soleil
    (429, 1.0, None, {}),                 # arc-en-ciel
    (458, 5.5, "Train de nuit", {'ss': 29.0, 'sec': 5.5, 'son': True}),  # portée à bout de bras au-dessus du groupe, son d'origine
    (465, 1.5, "Huế", {}),
    (491, 1.0, None, {}),                 # parc aquatique abandonné : le dragon
    (659, 2.0, None, F),                  # groupe sur le pont du dragon
    (506, 1.0, None, {}),                 # encens
    (518, 1.5, "Hội An", {}),
    (522, 1.5, None, F),                  # le groupe sous les parapluies
    (567, 1.0, None, {}),                 # bateaux paniers
    (604, 1.0, None, {}),
    (629, 1.5, None, {}),                 # flambée cours de cuisine (vidéo)
    (632, 1.0, None, {}),
    (640, 1.0, None, {}),                 # atelier lanternes
    (655, 1.0, None, {}),
    (673, 1.0, None, {}),
    (678, 1.0, None, {}),
    (679, 1.0, None, {}),                 # lanternes rouges sous la pluie
    (680, 1.0, None, {}),
    (682, 1.5, None, {'crop': '720:720:560:0', 'ss': 4.0}),                 # la rivière illuminée (vidéo)
    (685, 1.5, None, {'ss': 0.3}),        # vendeuse de lanternes sous la pluie (vidéo)
    (694, 1.0, None, {}),                 # bateau lanternes
    (704, 1.0, None, {}),                 # l'averse de nuit
    (709, 1.0, None, {}),                 # sieste dans l'avion
    (725, 1.5, "Củ Chi", {}),             # tunnels
    (735, 1.0, None, {}),
    (739, 1.0, None, {}),
    (762, 1.5, "Saïgon", {}),             # en scooter
    (766, 2.0, None, {'ss': 1.4}),        # food tour en scooter
    (770, 2.0, None, F),                  # groupe banh mi
    (776, 1.0, None, {}),                 # bouche de canard
    (812, 2.0, None, {'ss': 2.8}),        # selfie en scooter
    (813, 2.0, None, {'ss': 13.0}),       # scooter sur le pont illuminé
    (842, 1.5, "Mékong", {}),
    (846, 1.0, None, {}),
    (852, 1.0, None, {}),
    (864, 1.0, None, {}),                 # vin de serpent
    (880, 1.0, None, {}),
    (886, 1.0, None, {}),
    (891, 1.0, None, {}),                 # sieste dans le bus
    (893, 2.0, "Saïgon", F),              # dîner de groupe
    (914, 1.0, None, {}),
    (940, 1.0, None, {}),
    (953, 1.5, None, {}),                 # pont illuminé
    (799, 2.5, None, F),                  # groupe au marché, en entier
]
# Deux musiques possibles (MUSIQUE=A ou B), chaque plan dure un nombre entier de temps.
# A « Somewhere in Vietnam » : 84 BPM, plans jusqu'au temps 128 (91,4 s), puis la vraie fin du morceau
#   (temps 192 → fin) sous l'écran de fin.
# B « Vietnamese Romantic Lullaby » : 95 BPM, plans jusqu'au temps 136 (85,9 s), fondu de 3 s sur l'écran de fin.
import json, os
VARIANT = os.environ.get('MUSIQUE', 'A')
if VARIANT == 'A':
    BPM = 84; SHOTS_BEATS = 128; MUSIC_FILE = 'assets/musique.wav'; FADE = 1.2
else:
    BPM = 95; SHOTS_BEATS = 136; MUSIC_FILE = 'assets/musique-B.wav'; FADE = 3.0
BEAT = 60 / BPM
_C = json.load(open(os.path.join(os.path.dirname(__file__), '../../work/chrono.json')))
_VID = lambda i: bool(_C[i]['dur'])
def _beats():
    nb = []
    for k, (i, d, l, o) in enumerate(SHOTS):
        if k == 0: nb.append(6)
        elif 'sec' in o: nb.append(round(o['sec'] / BEAT))
        elif l: nb.append(2)
        elif o.get('fit') or _VID(i): nb.append(3)
        else: nb.append(1)
    # temps restants : aux photos paysage d'abord, puis aux photos tenues 1,0 s ou plus
    free = SHOTS_BEATS - sum(nb)
    order = [k for k, (i, d, l, o) in enumerate(SHOTS) if nb[k] == 1 and _C[i]['w'] > _C[i]['h']]
    order = order[:free]
    rest = [k for k, (i, d, l, o) in enumerate(SHOTS) if nb[k] == 1 and k not in order]
    need = free - len(order)
    order += [rest[int(j * len(rest) / need)] for j in range(need)] if need > 0 else []
    for k in order: nb[k] = 2
    assert sum(nb) == SHOTS_BEATS, sum(nb)
    return nb
SHOTS = [(i, round(n * BEAT, 4), l, o) for (i, d, l, o), n in zip(SHOTS, _beats())]
END_BG = 799                              # fond flouté de l'écran de fin
END = round(8 * BEAT, 4)
TITLE = ("Vietnam", "360°")
SUB = ("Hanoï · Ha Long · Hội An", "jusqu'au delta du Mékong")
DATES = "19.11 → 04.12.2026"
