import random

number = 0

prefixes = [
    "Plume", "Éclair", "Feuille", "Ombre", "Cœur", "Aile", "Griffe", "Flocon", "Flamme",
    "Nuage", "Lune", "Étoile", "Brume", "Vent", "Silex", "Poil", "Museau", "Patte", "Queue",
    "Ronce", "Épine", "Cri", "Torrent", "Sauterelle", "Écorce", "Chêne", "Zéphyr", "Ruisseau",
    "Tempête"
]


suffixes = [
    "pierre", "glaise", "argile", "silex", "granit", "marbre", "quartz", "obsidienne", "charbon", "cendre",
    "glace", "givre", "neige", "pluie", "brume", "rosée", "écorce", "bois", "chêne",
    "racine", "ronce", "feuille", "fleur", "pétale", "lierre", "mousse", "herbe", "roseau", "jonc",
    "sable", "poussière", "terre", "boue", "tourbe", "caillou", "galet", "rocher", "falaise", "grotte",
    "vent", "zéphyr", "torrent", "ruisseau", "flamme", "rouge", "orange", "jaune", "vert", "bleu"
]

voyelles = [
    "a", "e", "é", "i", "o", "u", "y"
]

couleurs = [
    "rouge", "orange", "jaune", "vert", "bleu"
]



while number < 5:
    premier_mot = random.choice(prefixes) + " "
    deuxieme_mot = random.choice(suffixes)
    deuxieme_mot_premiere_lettre = deuxieme_mot[0]
    if deuxieme_mot_premiere_lettre in voyelles and not deuxieme_mot in couleurs:
        milieu = "d'"
    elif not deuxieme_mot_premiere_lettre in voyelles and not deuxieme_mot in couleurs:
        milieu = "de "
    else:
        milieu = ""
    mot_final = premier_mot + milieu + deuxieme_mot
    print(mot_final)
    number += 1
print("Choisis ton préféré:")

input("Appuyez sur une entrée pour quitter")