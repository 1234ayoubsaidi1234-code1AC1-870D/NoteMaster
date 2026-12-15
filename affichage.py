from calculs import resultat
from calculs import classement
import os





def afficher_matrice(matrice):
    for i in range(len(matrice)):
        for j in range(len(matrice[i])):
            valeur = matrice[i][j]

            if valeur is None:
                if i == len(matrice) - 1:
                    valeur = "-"
                else:
                    valeur = "ABS"

            print(str(valeur).ljust(20), end="")

        print()



def afficher_histogramme(repartition_notes):
    total = 0

    for nombre in repartition_notes.values():
        total = total + nombre

    for categorie, nombre in repartition_notes.items():
        if total > 0:
            pourcentage = (nombre / total) * 100
        else:
            pourcentage = 0

        barre = "█" * nombre

        print(categorie, ":", barre, nombre, "stagiaires",
              "-", round(pourcentage, 2), "%")
        
        
        



def generer_bulletin(groupe, stagiaire):
    contenu = ""

    contenu = contenu + f"Bulletin de notes\n"
    contenu = contenu + f"Nom : {stagiaire['nom']}\n"
    contenu = contenu + f"Prenom : {stagiaire['prenom']}\n"
    contenu = contenu + f"CEF : {stagiaire['cef']}\n"

    contenu = contenu + "\n--- Notes ---\n"

    for i in range(len(groupe["modules"])):
        module = groupe["modules"][i]
        note = stagiaire["notes"][i]

        if note is None:
            note = "ABS"

        contenu = contenu + f"{module['code']} - {module['intitule']} : {note}\n"

    moyenne, mention_stagiaire = resultat(groupe, stagiaire)

    liste_classement = classement(groupe)

    rang = 0

    for element in liste_classement:
        if element[1]["cef"] == stagiaire["cef"]:
            rang = element[0]

    contenu = contenu + "\n--- Résultat ---\n"
    contenu = contenu + f"Moyenne : {moyenne}\n"
    contenu = contenu + f"Rang : {rang}\n"
    contenu = contenu + f"Mention : {mention_stagiaire}\n"

    return contenu    






def enregistrer_bulletin(cef, nom, contenu):
    os.makedirs("bulletins", exist_ok=True)

    chemin = f"bulletins/{cef}_{nom}.txt"

    with open(chemin, "w", encoding="utf-8") as fichier:
        fichier.write(contenu)

    print("Bulletin enregistré avec succès.")