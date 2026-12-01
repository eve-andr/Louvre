
def _cibles(role, verite):
    implique []
    innocente [
    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piegee = verite["innocente"]
    codes_visiteurs = [visiteur[0] for visiteur in VISITEURS]

    if role in ("contournement_alarme", "temoignage_contradictoire"):
        cible = complice if complice is not None else coupable
    if cible is not None:
        implique.append(cible)
