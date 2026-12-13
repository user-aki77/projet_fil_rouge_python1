
etudiants = []

def ajouter_etudiant():
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Âge : "))
    filiere = input("Filière : ")
    if age < 16:
        print("L'âge doit être supérieur ou égal à 16 ans.")
    elif matricule in etudiants:
        print("Ce matricule existe déjà.")
    else:
        etudiants.append(matricule)
        print("Enregistrement réussi !")

print("========================================")
print("GESTION DES ETUDIANTS")
print("========================================")
print("1. Ajouter un étudiant")
print("2. Afficher les étudiants")
print("3. Rechercher un étudiant")
print("4. Enregistrer les notes")
print("5. Afficher le bulletin d'un étudiant")
print("6. Afficher les statistiques")
print("7. Quitter")
print("========================================")
choix=input("Votre choix :")
if choix == "1" or "Ajouter un étudiant"  :
    ajouter_etudiant()

    
    
    
etudiant = {
"matricule": "ETU001",
"nom": "DIOP",
"prenom": "Ali",
"age": 20,
"filiere": "GELO"
}