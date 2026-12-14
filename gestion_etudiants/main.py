
etudiants = []

def ajouter_etudiant():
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

    if choix == "1":
        ajouter_etudiant()
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide ou pas encore disponible.")