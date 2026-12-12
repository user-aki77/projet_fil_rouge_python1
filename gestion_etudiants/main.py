etudiant={}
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
