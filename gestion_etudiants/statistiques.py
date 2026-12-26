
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


  
