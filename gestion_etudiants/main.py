
#partie 1

matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

    existe = False
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            existe = True

    if age < 16:
        print("L'âge doit être supérieur ou égal à 16 ans.")
    elif existe:
        print("Ce matricule existe déjà.")
    else:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }
        etudiants.append(etudiant)
        print("Enregistrement réussi !")

#Partie2 

choix = ""
while choix != "7":
    print("=" * 40)
    print(" GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)
    choix = input("Votre choix : ")


#Partie 3

etudiant = {
    "matricule": "",
    "nom": "",
    "prenom": "",
    "age": "",
    "filiere": ""
}

#Partie 4:

filieres_existantes = ("Gélo", "SRT", "DevWeb")

print(f"Filière disponible : {filieres_existantes}")

if filiere in filieres_existantes:
    print("La filière à la question la question 3 est disponible ")
else:
    print("La filière à la question la question 3 n’est pas disponible")

#Partie 5



etudiants = []

# test
etudiants.append({"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "Gélo"})
etudiants.append({"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT"})
etudiants.append({"matricule": "ETU003", "nom": "BA", "prenom": "Moussa", "age": 22, "filiere": "DevWeb"})

# Question 11 a) : ajouter plusieurs étudiants
nombre = int(input("Combien d'étudiants voulez-vous ajouter ? "))
compteur = 0
while compteur < nombre:
    print("--- Étudiant", compteur + 1, "---")
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

    existe = False
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            existe = True

    if age < 16:
        print("L'âge doit être supérieur ou égal à 16 ans.")
    elif existe:
        print("Ce matricule existe déjà.")
    elif filiere not in filieres_existantes:
        print("Cette filière n'existe pas.")
    else:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }
        etudiants.append(etudiant)
        print("Enregistrement réussi !")
    compteur = compteur + 1

# b) Afficher la liste complète
print("Liste des étudiants :")
for etudiant in etudiants:
    print(etudiant["matricule"], "|", etudiant["nom"], etudiant["prenom"], "|", etudiant["age"], "ans |", etudiant["filiere"])

# c) Nombre total d'étudiants
print("Nombre total d'étudiants :", len(etudiants))

# d) Rechercher un étudiant par matricule
recherche = input("Matricule à rechercher : ")
trouve = False
for etudiant in etudiants:
    if etudiant["matricule"] == recherche:
        print("Étudiant trouvé :", etudiant["nom"], etudiant["prenom"], "-", etudiant["filiere"])
        trouve = True
if not trouve:
    print("Aucun étudiant avec ce matricule")

# e) Afficher un étudiant à partir de son indice
indice = int(input("Indice de l'étudiant : "))
if indice >= 0 and indice < len(etudiants):
    print(etudiants[indice])
else:
    print("Indice invalide.")

# f) Vérifier si un étudiant appartient à la liste
candidat = {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "Gélo"}
if candidat in etudiants:
    print("Cet étudiant appartient à la liste.")
else:
    print("Cet étudiant n'appartient pas à la liste.")

# g) Trier les étudiants selon un critère (tri à bulles)
critere = input("Trier par (matricule, nom, prenom, age, filiere) : ")
if critere in ["matricule", "nom", "prenom", "age", "filiere"]:
    n = len(etudiants)
    i = 0
    while i < n - 1:
        j = 0
        while j < n - 1 - i:
            if etudiants[j][critere] > etudiants[j + 1][critere]:
                temp = etudiants[j]
                etudiants[j] = etudiants[j + 1]
                etudiants[j + 1] = temp
            j = j + 1
        i = i + 1
    for etudiant in etudiants:
        print(etudiant["matricule"], etudiant["nom"], etudiant["prenom"], etudiant["age"], etudiant["filiere"])
else:
    print("Critère invalide.")

#Partie 6

matricule = input("Matricule de l'étudiant : ")
etudiant_trouve = None
for etudiant in etudiants:
    if etudiant["matricule"] == matricule:
        etudiant_trouve = etudiant

if etudiant_trouve is None:
    print("Étudiant introuvable.")
else:
    note_python = float(input("Saisissez la note de Python : "))
    note_math = float(input("Saisissez la note de Mathématiques : "))
    note_anglais = float(input("Saisissez la note d'Anglais : "))

    if 0 <= note_python <= 20 and 0 <= note_math <= 20 and 0 <= note_anglais <= 20:
        notes = {
            "Python": note_python,
            "Mathématiques": note_math,
            "Anglais": note_anglais
        }
        etudiant_trouve["notes"] = notes
        moyenne = (note_python + note_math + note_anglais) / 3
        print("Notes enregistrées. Moyenne :", round(moyenne, 2))
    else:
        print("Les notes doivent être comprises entre 0 et 20.")
#Partie 8

nb_evalues = 0
nb_admis = 0
nb_ajournes = 0
somme = 0
meilleure = 0
plus_faible = 20

for etudiant in etudiants:
    if "notes" in etudiant:
        notes = etudiant["notes"]
        moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
        nb_evalues = nb_evalues + 1
        somme = somme + moyenne
        if moyenne >= 10:
            nb_admis = nb_admis + 1
        else:
            nb_ajournes = nb_ajournes + 1
        if moyenne > meilleure:
            meilleure = moyenne
        if moyenne < plus_faible:
            plus_faible = moyenne

print("=" * 34)
print("   STATISTIQUES DE LA CLASSE")
print("=" * 34)
print("Nombre d'étudiants :", len(etudiants))
print("Étudiants évalués :", nb_evalues)

if nb_evalues > 0:
    print("Étudiants admis :", nb_admis)
    print("Étudiants ajournés :", nb_ajournes)
    print(f"Moyenne de la classe : {somme / nb_evalues:.2f}")
    print(f"Meilleure moyenne : {meilleure:.2f}")
    print(f"Plus faible moyenne : {plus_faible:.2f}")
    print("Étudiants ayant une moyenne >= 15 :")
    for etudiant in etudiants:
        if "notes" in etudiant:
            notes = etudiant["notes"]
            moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
            if moyenne >= 15:
                print(f"- {etudiant['prenom']} {etudiant['nom']} : {moyenne:.2f}")
else:
    print("Aucun étudiant évalué pour le moment.")
print("=" * 34)
#Partie 9

def afficher_menu():
    print("=" * 40)
    print(" GESTION DES ETUDIANTS")
    print("=" * 40)
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("=" * 40)


def ajouter_etudiant(etudiants, filieres_existantes):
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")

    existe = False
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            existe = True

    if age < 16:
        print("L'âge doit être supérieur ou égal à 16 ans.")
    elif existe:
        print("Ce matricule existe déjà.")
    elif filiere not in filieres_existantes:
        print("Cette filière n'existe pas.")
    else:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }
        etudiants.append(etudiant)
        print("Enregistrement réussi !")


def afficher_etudiants(etudiants):
    if len(etudiants) == 0:
        print("Aucun étudiant enregistré.")
    else:
        for etudiant in etudiants:
            print(etudiant["matricule"], "|", etudiant["nom"], etudiant["prenom"], "|", etudiant["age"], "ans |", etudiant["filiere"])
        print("Nombre total d'étudiants :", len(etudiants))


def rechercher_etudiant(etudiants, matricule):
    for etudiant in etudiants:
        if etudiant["matricule"] == matricule:
            return etudiant
    return None


def calculer_moyenne(notes):
    total = 0
    for matiere in notes:
        total = total + notes[matiere]
    return total / len(notes)


def saisir_notes(etudiants):
    matricule = input("Matricule de l'étudiant : ")
    etudiant = rechercher_etudiant(etudiants, matricule)

    if etudiant is None:
        print("Étudiant introuvable.")
    else:
        note_python = float(input("Note de Python : "))
        note_math = float(input("Note de Mathématiques : "))
        note_anglais = float(input("Note d'Anglais : "))

        if 0 <= note_python <= 20 and 0 <= note_math <= 20 and 0 <= note_anglais <= 20:
            etudiant["notes"] = {
                "Python": note_python,
                "Mathématiques": note_math,
                "Anglais": note_anglais
            }
            moyenne = calculer_moyenne(etudiant["notes"])
            print("Notes enregistrées. Moyenne :", round(moyenne, 2))
        else:
            print("Les notes doivent être comprises entre 0 et 20.")


def generer_bulletin(etudiants):
    matricule = input("Matricule pour le bulletin : ")
    etudiant = rechercher_etudiant(etudiants, matricule)

    if etudiant is None:
        print("Étudiant introuvable.")
    elif "notes" not in etudiant:
        print("Aucune note enregistrée pour cet étudiant.")
    else:
        notes = etudiant["notes"]
        moyenne = calculer_moyenne(notes)
        if moyenne >= 10:
            decision = "ADMIS"
        else:
            decision = "AJOURNÉ"

        print("=" * 34)
        print("        BULLETIN DE NOTES")
        print("=" * 34)
        print("Matricule :", etudiant["matricule"])
        print("Nom       :", etudiant["nom"])
        print("Prénom    :", etudiant["prenom"])
        print("Matières            Notes")
        print("-" * 34)
        for matiere in notes:
            print(f"{matiere:<20}{notes[matiere]}")
        print("-" * 34)
        print(f"Moyenne générale    {moyenne:.2f}")
        print("Décision :", decision)
        print("=" * 34)


def statistiques_classe(etudiants):
    nb_evalues = 0
    nb_admis = 0
    nb_ajournes = 0
    somme = 0
    meilleure = 0
    plus_faible = 20

    for etudiant in etudiants:
        if "notes" in etudiant:
            moyenne = calculer_moyenne(etudiant["notes"])
            nb_evalues = nb_evalues + 1
            somme = somme + moyenne
            if moyenne >= 10:
                nb_admis = nb_admis + 1
            else:
                nb_ajournes = nb_ajournes + 1
            if moyenne > meilleure:
                meilleure = moyenne
            if moyenne < plus_faible:
                plus_faible = moyenne

    print("=" * 34)
    print("   STATISTIQUES DE LA CLASSE")
    print("=" * 34)
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", nb_evalues)

    if nb_evalues > 0:
        print("Étudiants admis :", nb_admis)
        print("Étudiants ajournés :", nb_ajournes)
        print(f"Moyenne de la classe : {somme / nb_evalues:.2f}")
        print(f"Meilleure moyenne : {meilleure:.2f}")
        print(f"Plus faible moyenne : {plus_faible:.2f}")
        print("Étudiants ayant une moyenne >= 15 :")
        for etudiant in etudiants:
            if "notes" in etudiant:
                moyenne = calculer_moyenne(etudiant["notes"])
                if moyenne >= 15:
                    print(f"- {etudiant['prenom']} {etudiant['nom']} : {moyenne:.2f}")
    else:
        print("Aucun étudiant évalué pour le moment.")
    print("=" * 34)


# Question 16 : fonction lambda
moyenne_trois = lambda a, b, c: (a + b + c) / 3
print(round(moyenne_trois(15, 12, 16), 2))   # test : affiche 14.33


# Programme principal
etudiants = []
filieres_existantes = ("Gélo", "SRT", "DevWeb")

choix = ""
while choix != "7":
    afficher_menu()
    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_etudiant(etudiants, filieres_existantes)
    elif choix == "2":
        afficher_etudiants(etudiants)
    elif choix == "3":
        matricule = input("Matricule à rechercher : ")
        etudiant = rechercher_etudiant(etudiants, matricule)
        if etudiant is None:
            print("Aucun étudiant avec ce matricule.")
        else:
            print(etudiant["matricule"], "|", etudiant["nom"], etudiant["prenom"], "|", etudiant["age"], "ans |", etudiant["filiere"])
    elif choix == "4":
        saisir_notes(etudiants)
    elif choix == "5":
        generer_bulletin(etudiants)
    elif choix == "6":
        statistiques_classe(etudiants)
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide.")