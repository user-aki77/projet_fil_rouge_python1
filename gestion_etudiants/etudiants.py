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

