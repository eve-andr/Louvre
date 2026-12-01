from utils import chemin
from utils import charger_fichier
from utils import ecrire_json

print(chemin("visiteurs.json"))
print(charger_fichier("visiteurs.json"))
ecrire_json(["Louvre", "Enquete"], "test.json")