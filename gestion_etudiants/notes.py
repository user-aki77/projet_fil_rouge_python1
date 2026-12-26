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

moyenne_trois = lambda a, b, c: (a + b + c) / 3
print(round(moyenne_trois(15, 12, 16), 2))
