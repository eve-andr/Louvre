def choisir_indices(type_affaire):
    if type_affaire == "faux_vol":
        L = ["I01", "I07", "I09", "I10"]
    elif type_affaire == "mise_en_scene":
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07", "I08"]
    else:
        L = ["I01", "I02", "I03", "I04", "I05", "I06", "I07"]

    return L