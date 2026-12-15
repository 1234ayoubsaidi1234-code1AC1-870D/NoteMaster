
import tkinter as tk
from tkinter import ttk, messagebox

from donnees import (
    ajouter_stagiaire,
    supprimer_stagiaire,
    ajouter_module,
    modifier_note,
    sauvegarder_groupe
)

from calculs import classement, statistiques_groupe
from validation import valider_coef
from affichage import generer_bulletin, enregistrer_bulletin


class NoteMasterApp:

    def __init__(self, root, groupe):

        self.root = root
        self.root.title("NoteMaster | Gestion scolaire")
        self.root.geometry("1200x750")
        self.root.minsize(1000, 650)
        self.root.configure(bg="#F1F5F9")

        self.groupe = groupe

        self.creer_style()
        self.creer_interface()

    # STYLE

    def creer_style(self):

        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Treeview",
            background="white",
            foreground="#1E293B",
            rowheight=35,
            fieldbackground="white",
            font=("Arial", 10)
        )

        style.configure(
            "Treeview.Heading",
            background="#E2E8F0",
            foreground="#172554",
            font=("Arial", 10, "bold")
        )

        style.configure(
            "TButton",
            font=("Arial", 10),
            padding=8
        )

    # INTERFACE PRINCIPALE

    def creer_interface(self):

        self.sidebar = tk.Frame(
            self.root,
            bg="#172554",
            width=230
        )

        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(
            self.sidebar,
            text="NoteMaster",
            bg="#172554",
            fg="white",
            font=("Arial", 23, "bold")
        ).pack(pady=(35, 5))

        tk.Label(
            self.sidebar,
            text="GESTION SCOLAIRE",
            bg="#172554",
            fg="#93C5FD",
            font=("Arial", 9, "bold")
        ).pack(pady=(0, 35))

        boutons = [
            ("Dashboard", self.page_dashboard),
            ("Stagiaires", self.page_stagiaires),
            ("Modules", self.page_modules),
            ("Notes", self.page_notes),
            ("Tableau des notes", self.page_tableau_notes),
            ("Statistiques", self.page_statistiques),
            ("Résultats", self.page_resultats)
        ]

        for texte, commande in boutons:

            tk.Button(
                self.sidebar,
                text="   " + texte,
                command=commande,
                bg="#172554",
                fg="white",
                activebackground="#2563EB",
                activeforeground="white",
                font=("Arial", 12),
                relief="flat",
                anchor="w",
                padx=20,
                pady=14,
                cursor="hand2"
            ).pack(fill="x", padx=10, pady=3)

        self.contenu = tk.Frame(
            self.root,
            bg="#F1F5F9"
        )

        self.contenu.pack(
            side="left",
            fill="both",
            expand=True
        )

        self.page_dashboard()

    # OUTILS D'AFFICHAGE

    def vider_contenu(self):

        for widget in self.contenu.winfo_children():
            widget.destroy()

    def titre_page(self, titre, description):

        tk.Label(
            self.contenu,
            text=titre,
            bg="#F1F5F9",
            fg="#172554",
            font=("Arial", 25, "bold")
        ).pack(anchor="w", padx=30, pady=(25, 5))

        tk.Label(
            self.contenu,
            text=description,
            bg="#F1F5F9",
            fg="#64748B",
            font=("Arial", 11)
        ).pack(anchor="w", padx=30, pady=(0, 20))

    # DASHBOARD

    def page_dashboard(self):

        self.vider_contenu()

        self.titre_page(
            "Dashboard",
            "Bienvenue dans NoteMaster"
        )

        cartes = tk.Frame(
            self.contenu,
            bg="#F1F5F9"
        )

        cartes.pack(fill="x", padx=30)

        donnees = [
            ("Stagiaires", len(self.groupe["stagiaires"])),
            ("Modules", len(self.groupe["modules"]))
        ]

        for titre, valeur in donnees:

            carte = tk.Frame(
                cartes,
                bg="white",
                padx=35,
                pady=25
            )

            carte.pack(
                side="left",
                fill="x",
                expand=True,
                padx=8
            )

            tk.Label(
                carte,
                text=titre,
                bg="white",
                fg="#64748B",
                font=("Arial", 12)
            ).pack(anchor="w")

            tk.Label(
                carte,
                text=str(valeur),
                bg="white",
                fg="#2563EB",
                font=("Arial", 27, "bold")
            ).pack(anchor="w", pady=10)

        tk.Label(
            self.contenu,
            text="NoteMaster - Gestion des notes et des stagiaires",
            bg="#F1F5F9",
            fg="#64748B",
            font=("Arial", 12)
        ).pack(pady=50)

    # STAGIAIRES

    def page_stagiaires(self):

        self.vider_contenu()

        self.titre_page(
            "Gestion des stagiaires",
            "Ajouter, rechercher, modifier et supprimer des stagiaires"
        )

        form = tk.LabelFrame(
            self.contenu,
            text=" Nouveau stagiaire ",
            bg="white",
            padx=15,
            pady=15
        )

        form.pack(fill="x", padx=30, pady=10)

        tk.Label(
            form,
            text="CEF :",
            bg="white"
        ).grid(row=0, column=0, padx=5, pady=8)

        self.cef_entry = ttk.Entry(form, width=25)
        self.cef_entry.grid(row=0, column=1, padx=5)

        tk.Label(
            form,
            text="Nom :",
            bg="white"
        ).grid(row=0, column=2, padx=5)

        self.nom_entry = ttk.Entry(form, width=25)
        self.nom_entry.grid(row=0, column=3, padx=5)

        tk.Label(
            form,
            text="Prénom :",
            bg="white"
        ).grid(row=1, column=0, padx=5, pady=8)

        self.prenom_entry = ttk.Entry(form, width=25)
        self.prenom_entry.grid(row=1, column=1, padx=5)

        ttk.Button(
            form,
            text="Ajouter",
            command=self.action_ajouter_stagiaire
        ).grid(row=1, column=3, padx=5)

        recherche = tk.Frame(
            self.contenu,
            bg="#F1F5F9"
        )

        recherche.pack(fill="x", padx=30, pady=15)

        self.recherche_entry = ttk.Entry(
            recherche,
            width=35
        )

        self.recherche_entry.pack(side="left")

        ttk.Button(
            recherche,
            text="Rechercher",
            command=self.action_rechercher
        ).pack(side="left", padx=8)

        ttk.Button(
            self.contenu,
            text="Modifier stagiaire",
            command=self.action_modifier_stagiaire
        ).pack(pady=5)

        ttk.Button(
            recherche,
            text="Actualiser",
            command=self.actualiser_stagiaires
        ).pack(side="left")

        colonnes = ("cef", "nom", "prenom")

        self.tableau_stagiaires = ttk.Treeview(
            self.contenu,
            columns=colonnes,
            show="headings",
            height=12
        )

        self.tableau_stagiaires.heading("cef", text="CEF")
        self.tableau_stagiaires.heading("nom", text="Nom")
        self.tableau_stagiaires.heading("prenom", text="Prénom")

        self.tableau_stagiaires.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=10
        )

        ttk.Button(
            self.contenu,
            text="Supprimer le stagiaire sélectionné",
            command=self.action_supprimer_stagiaire
        ).pack(anchor="e", padx=30, pady=15)

        self.actualiser_stagiaires()

    def actualiser_stagiaires(self):

        for ligne in self.tableau_stagiaires.get_children():
            self.tableau_stagiaires.delete(ligne)

        for stagiaire in self.groupe["stagiaires"]:

            self.tableau_stagiaires.insert(
                "",
                "end",
                values=(
                    stagiaire["cef"],
                    stagiaire["nom"],
                    stagiaire["prenom"]
                )
            )

    def action_ajouter_stagiaire(self):

        try:

            cef = self.cef_entry.get()
            nom = self.nom_entry.get()
            prenom = self.prenom_entry.get()

            ajouter_stagiaire(
                self.groupe,
                cef,
                nom,
                prenom
            )

            sauvegarder_groupe(self.groupe)

            self.cef_entry.delete(0, tk.END)
            self.nom_entry.delete(0, tk.END)
            self.prenom_entry.delete(0, tk.END)

            self.actualiser_stagiaires()

            messagebox.showinfo(
                "Succès",
                "Stagiaire ajouté avec succès."
            )

        except ValueError as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

    def action_supprimer_stagiaire(self):

        selection = self.tableau_stagiaires.selection()

        if not selection:

            messagebox.showwarning(
                "Attention",
                "Sélectionnez un stagiaire."
            )

            return

        valeurs = self.tableau_stagiaires.item(
            selection[0],
            "values"
        )

        cef = valeurs[0]

        confirmation = messagebox.askyesno(
            "Confirmation",
            "Voulez-vous supprimer ce stagiaire ?"
        )

        if confirmation:

            resultat = supprimer_stagiaire(
                self.groupe,
                cef
            )

            if resultat:

                sauvegarder_groupe(self.groupe)
                self.actualiser_stagiaires()

                messagebox.showinfo(
                    "Succès",
                    "Stagiaire supprimé avec succès."
                )

            else:

                messagebox.showerror(
                    "Erreur",
                    "Stagiaire introuvable."
                )

    def action_rechercher(self):

        recherche = self.recherche_entry.get().strip().lower()

        for ligne in self.tableau_stagiaires.get_children():
            self.tableau_stagiaires.delete(ligne)

        for stagiaire in self.groupe["stagiaires"]:

            if (
                recherche in stagiaire["nom"].lower()
                or recherche in stagiaire["cef"].lower()
            ):

                self.tableau_stagiaires.insert(
                    "",
                    "end",
                    values=(
                        stagiaire["cef"],
                        stagiaire["nom"],
                        stagiaire["prenom"]
                    )
                )

    def action_modifier_stagiaire(self):

        selection = self.tableau_stagiaires.selection()

        if not selection:

            messagebox.showwarning(
                "Attention",
                "Veuillez sélectionner un stagiaire."
            )

            return

        valeurs = self.tableau_stagiaires.item(
            selection[0],
            "values"
        )

        cef_actuel = str(valeurs[0])

        stagiaire = None

        for element in self.groupe["stagiaires"]:

            if element["cef"] == cef_actuel:
                stagiaire = element
                break

        if stagiaire is None:

            messagebox.showerror(
                "Erreur",
                "Stagiaire introuvable."
            )

            return

        fenetre = tk.Toplevel(self.root)
        fenetre.title("Modifier stagiaire")
        fenetre.geometry("350x300")
        fenetre.transient(self.root)
        fenetre.grab_set()

        tk.Label(fenetre, text="CEF :").pack(pady=5)

        entree_cef = ttk.Entry(fenetre)
        entree_cef.pack()
        entree_cef.insert(0, stagiaire["cef"])

        tk.Label(fenetre, text="Nom :").pack(pady=5)

        entree_nom = ttk.Entry(fenetre)
        entree_nom.pack()
        entree_nom.insert(0, stagiaire["nom"])

        tk.Label(fenetre, text="Prénom :").pack(pady=5)

        entree_prenom = ttk.Entry(fenetre)
        entree_prenom.pack()
        entree_prenom.insert(0, stagiaire["prenom"])

        def enregistrer():

            from validation import valider_cef

            try:

                nouveau_cef = valider_cef(entree_cef.get())
                nouveau_nom = entree_nom.get().strip()
                nouveau_prenom = entree_prenom.get().strip()

                if not nouveau_nom or not nouveau_prenom:

                    raise ValueError(
                        "Le nom et le prénom sont obligatoires."
                    )

                for element in self.groupe["stagiaires"]:

                    if (
                        element["cef"] == nouveau_cef
                        and element is not stagiaire
                    ):

                        raise ValueError(
                            "Ce CEF existe déjà."
                        )

                stagiaire["cef"] = nouveau_cef
                stagiaire["nom"] = nouveau_nom.upper()
                stagiaire["prenom"] = nouveau_prenom.capitalize()

                sauvegarder_groupe(self.groupe)

                fenetre.destroy()
                self.page_stagiaires()

                messagebox.showinfo(
                    "Succès",
                    "Stagiaire modifié avec succès."
                )

            except ValueError as erreur:

                messagebox.showerror(
                    "Erreur",
                    str(erreur)
                )

        ttk.Button(
            fenetre,
            text="Enregistrer",
            command=enregistrer
        ).pack(pady=20)

    # MODULES

    def page_modules(self):

        self.vider_contenu()

        self.titre_page(
            "Gestion des modules",
            "Ajouter et consulter les modules"
        )

        form = tk.LabelFrame(
            self.contenu,
            text=" Nouveau module ",
            bg="white",
            padx=15,
            pady=15
        )

        form.pack(fill="x", padx=30, pady=10)

        self.code_entry = ttk.Entry(form, width=20)
        self.intitule_entry = ttk.Entry(form, width=25)
        self.coef_entry = ttk.Entry(form, width=10)

        tk.Label(
            form,
            text="Code :",
            bg="white"
        ).grid(row=0, column=0, padx=5)

        self.code_entry.grid(row=0, column=1, padx=5)

        tk.Label(
            form,
            text="Intitulé :",
            bg="white"
        ).grid(row=0, column=2, padx=5)

        self.intitule_entry.grid(row=0, column=3, padx=5)

        tk.Label(
            form,
            text="Coef :",
            bg="white"
        ).grid(row=0, column=4, padx=5)

        self.coef_entry.grid(row=0, column=5, padx=5)

        ttk.Button(
            form,
            text="Ajouter module",
            command=self.action_ajouter_module
        ).grid(row=1, column=3, pady=12)

        colonnes = ("code", "intitule", "coef")

        self.tableau_modules = ttk.Treeview(
            self.contenu,
            columns=colonnes,
            show="headings",
            height=14
        )

        for colonne in colonnes:

            self.tableau_modules.heading(
                colonne,
                text=colonne.capitalize()
            )

        self.tableau_modules.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        self.actualiser_modules()

    def action_ajouter_module(self):

        try:

            code = self.code_entry.get().strip()
            intitule = self.intitule_entry.get().strip()

            if not code or not intitule:

                raise ValueError(
                    "Tous les champs sont obligatoires."
                )

            coef = valider_coef(self.coef_entry.get())

            for module in self.groupe["modules"]:

                if module["code"] == code:

                    raise ValueError(
                        "Ce code existe déjà."
                    )

            module = {
                "code": code,
                "intitule": intitule,
                "coef": coef
            }

            ajouter_module(self.groupe, module)

            sauvegarder_groupe(self.groupe)

            self.actualiser_modules()

            self.code_entry.delete(0, tk.END)
            self.intitule_entry.delete(0, tk.END)
            self.coef_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Succès",
                "Module ajouté avec succès."
            )

        except ValueError as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

    def actualiser_modules(self):

        for ligne in self.tableau_modules.get_children():
            self.tableau_modules.delete(ligne)

        for module in self.groupe["modules"]:

            self.tableau_modules.insert(
                "",
                "end",
                values=(
                    module["code"],
                    module["intitule"],
                    module["coef"]
                )
            )

    # NOTES

    def page_notes(self):

        self.vider_contenu()

        self.titre_page(
            "Gestion des notes",
            "Saisir ou modifier les notes des stagiaires"
        )

        form = tk.LabelFrame(
            self.contenu,
            text=" Saisie d'une note ",
            bg="white",
            padx=20,
            pady=20
        )

        form.pack(fill="x", padx=30, pady=15)

        tk.Label(
            form,
            text="Stagiaire :",
            bg="white"
        ).grid(row=0, column=0, padx=8, pady=10)

        self.note_stagiaire = ttk.Combobox(
            form,
            state="readonly",
            width=35
        )

        self.note_stagiaire.grid(row=0, column=1, padx=8)

        tk.Label(
            form,
            text="Module :",
            bg="white"
        ).grid(row=1, column=0, padx=8, pady=10)

        self.note_module = ttk.Combobox(
            form,
            state="readonly",
            width=35
        )

        self.note_module.grid(row=1, column=1, padx=8)

        tk.Label(
            form,
            text="Note :",
            bg="white"
        ).grid(row=2, column=0, padx=8, pady=10)

        self.note_entry = ttk.Entry(form, width=38)
        self.note_entry.grid(row=2, column=1, padx=8)

        ttk.Button(
            form,
            text="Enregistrer la note",
            command=self.action_modifier_note
        ).grid(row=3, column=1, pady=15)

        self.note_stagiaire["values"] = [
            f'{s["cef"]} - {s["nom"]} {s["prenom"]}'
            for s in self.groupe["stagiaires"]
        ]

        self.note_module["values"] = [
            f'{m["code"]} - {m["intitule"]}'
            for m in self.groupe["modules"]
        ]

        tk.Label(
            self.contenu,
            text="Laissez la note vide pour conserver la note actuelle.",
            bg="#F1F5F9",
            fg="#64748B"
        ).pack(pady=10)

    def action_modifier_note(self):

        try:

            stagiaire_selection = self.note_stagiaire.get()
            module_selection = self.note_module.get()

            valeur = self.note_entry.get().strip()

            if not stagiaire_selection or not module_selection:

                raise ValueError(
                    "Sélectionnez un stagiaire et un module."
                )

            if valeur == "":

                messagebox.showinfo(
                    "Information",
                    "Aucune modification effectuée."
                )

                return

            cef = stagiaire_selection.split(" - ")[0]
            code = module_selection.split(" - ")[0]

            indice = next(
                i
                for i, module in enumerate(self.groupe["modules"])
                if module["code"] == code
            )

            resultat = modifier_note(
                self.groupe,
                cef,
                indice,
                valeur
            )

            if not resultat:

                raise ValueError(
                    "Stagiaire introuvable."
                )

            sauvegarder_groupe(self.groupe)

            self.note_entry.delete(0, tk.END)

            messagebox.showinfo(
                "Succès",
                "Note enregistrée."
            )

        except (ValueError, StopIteration, IndexError) as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )

    # TABLEAU DES NOTES

    def page_tableau_notes(self):

        self.vider_contenu()

        self.titre_page(
            "Tableau des notes",
            "Consulter les notes de tous les stagiaires"
        )

        colonnes = ["stagiaire"]

        for i in range(len(self.groupe["modules"])):
            colonnes.append(f"module_{i}")

        self.tableau_notes = ttk.Treeview(
            self.contenu,
            columns=colonnes,
            show="headings",
            height=15
        )

        self.tableau_notes.heading(
            "stagiaire",
            text="Stagiaire"
        )

        self.tableau_notes.column(
            "stagiaire",
            width=220,
            anchor="center"
        )

        for i, module in enumerate(self.groupe["modules"]):

            colonne = f"module_{i}"

            self.tableau_notes.heading(
                colonne,
                text=module["code"]
            )

            self.tableau_notes.column(
                colonne,
                width=110,
                anchor="center"
            )

        self.tableau_notes.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        ttk.Button(
            self.contenu,
            text="Actualiser",
            command=self.actualiser_tableau_notes
        ).pack(pady=10)

        self.actualiser_tableau_notes()

    def actualiser_tableau_notes(self):

        for ligne in self.tableau_notes.get_children():
            self.tableau_notes.delete(ligne)

        for stagiaire in self.groupe["stagiaires"]:

            valeurs = [
                stagiaire["nom"] + " " + stagiaire["prenom"]
            ]

            for i in range(len(self.groupe["modules"])):

                if i < len(stagiaire["notes"]):
                    note = stagiaire["notes"][i]
                else:
                    note = None

                if note is None:
                    valeurs.append("ABS")
                else:
                    valeurs.append(note)

            self.tableau_notes.insert(
                "",
                "end",
                values=valeurs
            )

    # STATISTIQUES

    def page_statistiques(self):

        self.vider_contenu()

        self.titre_page(
            "Statistiques",
            "Consulter les statistiques des modules"
        )

        if not self.groupe["modules"]:

            tk.Label(
                self.contenu,
                text="Aucun module disponible."
            ).pack(pady=20)

            return

        tk.Label(
            self.contenu,
            text="Choisir un module :"
        ).pack(pady=10)

        modules = [
            f"{module['code']} - {module['intitule']}"
            for module in self.groupe["modules"]
        ]

        choix = tk.StringVar(value=modules[0])

        liste_modules = ttk.Combobox(
            self.contenu,
            textvariable=choix,
            values=modules,
            state="readonly"
        )

        liste_modules.pack(pady=10)

        resultat = tk.Label(
            self.contenu,
            text="",
            justify="left",
            font=("Arial", 12)
        )

        resultat.pack(pady=20)

        def afficher_statistiques():

            indice = liste_modules.current()

            if indice < 0:
                return

            stats = statistiques_groupe(
                self.groupe,
                indice
            )

            texte = (
                f"Moyenne : {stats['moyenne']}\n"
                f"Note minimale : {stats['min']}\n"
                f"Note maximale : {stats['max']}\n"
                f"Taux de réussite : {stats['reussite']} %\n"
                f"Nombre d'absents : {stats['absents']}"
            )

            resultat.config(text=texte)

        ttk.Button(
            self.contenu,
            text="Afficher",
            command=afficher_statistiques
        ).pack(pady=10)

        afficher_statistiques()

    # RESULTATS

    def page_resultats(self):

        self.vider_contenu()

        self.titre_page(
            "Résultats",
            "Classement général des stagiaires"
        )

        colonnes = (
            "rang",
            "cef",
            "nom",
            "prenom",
            "moyenne",
            "mention"
        )

        self.tableau_resultats = ttk.Treeview(
            self.contenu,
            columns=colonnes,
            show="headings",
            height=15
        )

        titres = {
            "rang": "Rang",
            "cef": "CEF",
            "nom": "Nom",
            "prenom": "Prénom",
            "moyenne": "Moyenne",
            "mention": "Mention"
        }

        for colonne in colonnes:

            self.tableau_resultats.heading(
                colonne,
                text=titres[colonne]
            )

        self.tableau_resultats.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=20
        )

        ttk.Button(
            self.contenu,
            text="Actualiser les résultats",
            command=self.actualiser_resultats
        ).pack(anchor="e", padx=30, pady=10)

        ttk.Button(
            self.contenu,
            text="Exporter les bulletins",
            command=self.action_bulletins
        ).pack(anchor="e", padx=30, pady=5)

        self.actualiser_resultats()

    def actualiser_resultats(self):

        for ligne in self.tableau_resultats.get_children():
            self.tableau_resultats.delete(ligne)

        resultats = classement(self.groupe)

        for rang, stagiaire, moyenne, mention in resultats:

            self.tableau_resultats.insert(
                "",
                "end",
                values=(
                    rang,
                    stagiaire["cef"],
                    stagiaire["nom"],
                    stagiaire["prenom"],
                    moyenne,
                    mention
                )
            )

    # BULLETINS

    def action_bulletins(self):

        if not self.groupe["stagiaires"]:

            messagebox.showwarning(
                "Attention",
                "Aucun stagiaire disponible."
            )

            return

        if not self.groupe["modules"]:

            messagebox.showwarning(
                "Attention",
                "Aucun module disponible."
            )

            return

        try:

            for stagiaire in self.groupe["stagiaires"]:

                contenu = generer_bulletin(
                    self.groupe,
                    stagiaire
                )

                enregistrer_bulletin(
                    stagiaire["cef"],
                    stagiaire["nom"],
                    contenu
                )

            messagebox.showinfo(
                "Succès",
                "Les bulletins ont été enregistrés."
            )

        except (OSError, ValueError, KeyError, IndexError) as erreur:

            messagebox.showerror(
                "Erreur",
                str(erreur)
            )
