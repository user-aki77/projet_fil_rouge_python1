from menu import afficher_menu
from etudiants import ajouter_etudiant, afficher_etudiants, rechercher_etudiant
from notes import saisir_notes, generer_bulletin
from statistiques import statistiques_classe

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