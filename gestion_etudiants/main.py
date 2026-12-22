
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
