import math





def moyenne_ponderee(groupe, stagiaire):
    total = 0
    total_coef = 0

    for i in range(len(groupe["modules"])):
        note = stagiaire["notes"][i]
        coef = groupe["modules"][i]["coef"]

        if note is None:
            note = 0

        total = total + (note * coef)
        total_coef = total_coef + coef

    if total_coef == 0:
        return 0

    moyenne = total / total_coef

    return round(moyenne, 2)




def mention(moyenne):

    if moyenne < 10:
        return "Non admis"

    elif moyenne < 12:
        return "Passable"

    elif moyenne < 14:
        return "Assez bien"

    elif moyenne < 16:
        return "Bien"

    else:
        return "Très bien"
    
    
    
def resultat(groupe, stagiaire):
    moyenne = moyenne_ponderee(groupe, stagiaire)

    mention_stagiaire = mention(moyenne)

    return moyenne, mention_stagiaire




def construire_matrice(groupe):
    matrice = []

    entete = ["Stagiaire"]

    for module in groupe["modules"]:
        entete.append(module["code"])

    entete.append("Moyenne")
    matrice.append(entete)

    for stagiaire in groupe["stagiaires"]:
        ligne = []

        nom_complet = stagiaire["nom"] + " " + stagiaire["prenom"]
        ligne.append(nom_complet)

        for note in stagiaire["notes"]:
            ligne.append(note)

        moyenne = moyenne_ponderee(groupe, stagiaire)
        ligne.append(moyenne)

        matrice.append(ligne)

    ligne_moyennes = ["Moyenne module"]

    for i in range(len(groupe["modules"])):
        total = 0
        nombre_notes = 0

        for stagiaire in groupe["stagiaires"]:
            note = stagiaire["notes"][i]

            if note is not None:
                total = total + note
                nombre_notes = nombre_notes + 1

        if nombre_notes > 0:
            moyenne_module = round(total / nombre_notes, 2)
        else:
            moyenne_module = None

        ligne_moyennes.append(moyenne_module)

    ligne_moyennes.append("-")
    matrice.append(ligne_moyennes)

    return matrice





def tri_insertion(liste, cle, decroissant=False):
    copie = liste[:]

    for i in range(1, len(copie)):
        valeur = copie[i]
        valeur_cle = cle(valeur)
        j = i - 1

        while j >= 0:
            if decroissant:
                if cle(copie[j]) < valeur_cle:
                    copie[j + 1] = copie[j]
                    j = j - 1
                else:
                    break
            else:
                if cle(copie[j]) > valeur_cle:
                    copie[j + 1] = copie[j]
                    j = j - 1
                else:
                    break

        copie[j + 1] = valeur

    return copie





def classement(groupe):
    resultats = []

    for stagiaire in groupe["stagiaires"]:
        moyenne = moyenne_ponderee(groupe, stagiaire)
        mention_stagiaire = mention(moyenne)

        resultats.append((stagiaire, moyenne, mention_stagiaire))

    resultats = tri_insertion(
        resultats,
        lambda resultat: (-resultat[1], resultat[0]["nom"])
    )

    classement_final = []
    rang = 0
    moyenne_precedente = None

    for i in range(len(resultats)):
        stagiaire, moyenne, mention_stagiaire = resultats[i]

        if i == 0 or moyenne != moyenne_precedente:
            rang = i + 1

        classement_final.append(
            (rang, stagiaire, moyenne, mention_stagiaire)
        )

        moyenne_precedente = moyenne

    return classement_final






def stats_module(groupe, indice):
    notes = []
    absents = 0

    for stagiaire in groupe["stagiaires"]:
        note = stagiaire["notes"][indice]

        if note is None:
            absents = absents + 1
            note = 0

        notes.append(note)

    nombre = len(notes)

    if nombre == 0:
        return {
            "min": 0,
            "max": 0,
            "moyenne": 0,
            "ecart_type": 0,
            "taux_reussite": 0,
            "absents": 0
        }

    petite_note = notes[0]
    grande_note = notes[0]
    total = 0
    reussites = 0

    for note in notes:
        if note < petite_note:
            petite_note = note

        if note > grande_note:
            grande_note = note

        total = total + note

        if note >= 10:
            reussites = reussites + 1

    moyenne = total / nombre

    somme_carres = 0

    for note in notes:
        somme_carres = somme_carres + (note - moyenne) ** 2

    ecart_type = math.sqrt(somme_carres / nombre)

    taux_reussite = (reussites / nombre) * 100

    return {
        "min": petite_note,
        "max": grande_note,
        "moyenne": round(moyenne, 2),
        "ecart_type": round(ecart_type, 2),
        "taux_reussite": round(taux_reussite, 2),
        "absents": absents
    }




def repartition(groupe, indice):
    repartition_notes = {
        "[0, 8[": 0,
        "[8, 10[": 0,
        "[10, 14[": 0,
        "[14, 20]": 0
    }

    for stagiaire in groupe["stagiaires"]:
        note = stagiaire["notes"][indice]

        if note is None:
            note = 0

        if note < 8:
            repartition_notes["[0, 8["] += 1

        elif note < 10:
            repartition_notes["[8, 10["] += 1

        elif note < 14:
            repartition_notes["[10, 14["] += 1

        else:
            repartition_notes["[14, 20]"] += 1

    return repartition_notes





def statistiques_groupe(groupe, indice):
    notes = []
    absents = 0

    for stagiaire in groupe["stagiaires"]:
        if indice < len(stagiaire["notes"]):
            note = stagiaire["notes"][indice]
        else:
            note = None

        if note is None:
            absents += 1
        else:
            notes.append(note)

    if len(notes) == 0:
        return {
            "moyenne": 0,
            "min": 0,
            "max": 0,
            "reussite": 0,
            "absents": absents
        }

    moyenne = sum(notes) / len(notes)
    reussites = sum(1 for note in notes if note >= 10)
    taux_reussite = (reussites / len(notes)) * 100

    return {
        "moyenne": round(moyenne, 2),
        "min": min(notes),
        "max": max(notes),
        "reussite": round(taux_reussite, 2),
        "absents": absents
    }

