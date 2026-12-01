def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        L = ["I01", "I07", "I09", "I10"]
    elif type_affaire == "mise_en_scene":
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08"]
    else:
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]

    return L

from personnages import VISITEURS


def _cibles(role, verite):
    implique = []
    innocente = []

    coupable = verite["coupable_principal"]
    complice = verite["complice"]
    piegee = verite["innocente"]

    codes_visiteurs = []
    for visiteur in VISITEURS:
        codes_visiteurs.append(visiteur[0])

    if role == "contournement_alarme" or role == "temoignage_contradictoire":
        if complice != None:
            cible = complice
        else:
            cible = coupable

        if cible != None:
            implique.append(cible)

    elif role == "empreinte_gants" or role == "chronologie_trou":
        if coupable != None:
            implique.append(coupable)

    elif role == "extrait_camera":
        if verite["type_affaire"] == "mise_en_scene":
            if piegee != None:
                implique.append(piegee)
        else:
            if coupable != None:
                implique.append(coupable)
    elif role == "mise_en_scene":
        if piegee != None:
            implique.append(piegee)

    elif role == "alibi_solide":
        for code in codes_visiteurs:
            if code != coupable and code != piegee:
                innocente.append(code)

    elif role == "faux_vol":
        for code in codes_visiteurs:
            innocente.append(code)

    return implique, innocente