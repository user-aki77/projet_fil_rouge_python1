
matricule=input("Saisissez la matricule de l'etudiant: ")
nom=input("Saisissez son nom: ")
prenom=input("son prenom: ")
age=input(int("son age: "))
filiere=input("sa filiere: ")

if (age >=16)and(matricule not in etudiant):
    print("Enregistrement reussi!")
    print(f"l'etudiant {nom} {prénom} avec la matricule {matricule} est enregistré !)
elif age<16 :
    print("L'age que vous avez saisi est inferieur a 16 ")
elif matricule in etudiant :
    print("la matricule saisie existe deja ")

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
if choix = 1 :
    