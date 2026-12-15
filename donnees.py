
import json
import os

from validation import valider_cef, valider_note
from datetime import datetime
from calculs import classement


FICHIER = os.path.join("data", "groupe.json")


def sauvegarder_groupe(groupe):
    os.makedirs("data", exist_ok=True)

    with open(FICHIER, "w", encoding="utf-8") as fichier:
        json.dump(groupe, fichier, indent=2, ensure_ascii=False)


def charger_groupe():
    os.makedirs("data", exist_ok=True)

    try:
        with open(FICHIER, "r", encoding="utf-8") as fichier:
            return json.load(fichier)

    except FileNotFoundError:
        return {
            "groupe": "",
            "annee": "",
            "modules": [],
            "stagiaires": []
        }

    except json.JSONDecodeError:
        raise ValueError("Le fichier JSON est invalide.")


def ajouter_stagiaire(groupe, cef, nom, prenom):

    cef = valider_cef(cef)

    for stagiaire in groupe["stagiaires"]:
        if stagiaire["cef"] == cef:
            raise ValueError("Ce CEF existe déjà.")

    if not nom.strip() or not prenom.strip():
        raise ValueError("Le nom et le prénom sont obligatoires.")

    stagiaire = {
        "cef": cef,
        "nom": nom.strip().upper(),
        "prenom": prenom.strip().capitalize(),
        "notes": [None] * len(groupe["modules"])
    }

    groupe["stagiaires"].append(stagiaire)

    return groupe


def supprimer_stagiaire(groupe, cef):

    for stagiaire in groupe["stagiaires"]:
        if stagiaire["cef"] == cef:
            groupe["stagiaires"].remove(stagiaire)
            return True

    return False


def rechercher_nom(groupe, nom):

    resultats = []

    for stagiaire in groupe["stagiaires"]:
        if nom.lower() in stagiaire["nom"].lower():
            resultats.append(stagiaire)

    return resultats


def modifier_note(groupe, cef, indice, valeur):

    for stagiaire in groupe["stagiaires"]:

        if stagiaire["cef"] == cef:

            note = valider_note(valeur)
            stagiaire["notes"][indice] = note

            return True

    return False


def ajouter_module(groupe, module):

    groupe["modules"].append(module)

    for stagiaire in groupe["stagiaires"]:
        stagiaire["notes"].append(None)

    return groupe


def construire_resultats(groupe):

    liste_classement = classement(groupe)

    resultats = []

    for element in liste_classement:

        rang, stagiaire, moyenne, mention_stagiaire = element

        resultat_stagiaire = {
            "rang": rang,
            "cef": stagiaire["cef"],
            "nom": stagiaire["nom"],
            "prenom": stagiaire["prenom"],
            "moyenne": moyenne,
            "mention": mention_stagiaire
        }

        resultats.append(resultat_stagiaire)

    donnees_export = {
        "groupe": groupe["groupe"],
        "date_export": datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        ),
        "effectif": len(groupe["stagiaires"]),
        "resultats": resultats
    }

    return donnees_export


def exporter_resultats(groupe):

    donnees_export = construire_resultats(groupe)

    os.makedirs("data", exist_ok=True)

    with open(
        "data/resultats_DEV102.json",
        "w",
        encoding="utf-8"
    ) as fichier:

        json.dump(
            donnees_export,
            fichier,
            indent=2,
            ensure_ascii=False
        )

    return True
