from utils import charger_fichier

def _lire_personnages(nom_fichier):
    donnees = charger_fichier(nom_fichier)
    personnages = []
    for personnage in donnees:
        personnages.append((personnage["code"], personnage["nom"], personnage["role"]))
    return tuple(personnages)
VISITEURS = _lire_personnages("visiteurs.json")
EMPLOYES = _lire_personnages("employes.json")
CODES = {}
for code, nom, role in VISITEURS + EMPLOYES:
    CODES[code] = nom