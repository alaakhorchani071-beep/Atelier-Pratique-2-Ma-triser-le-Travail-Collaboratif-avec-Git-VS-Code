def traiter_donnees(liste_entrees):
    resultats = []
    vus = set()

    for i in range(len(liste_entrees)):
        element = liste_entrees[i]

        if element not in vus:
            valeur_calculee = element * 1.5
            resultats.append(valeur_calculee)
            vus.add(element)

    return resultats


donnees_test = [10, 20, 10, 30, 40]

print("Début du traitement...")
final = traiter_donnees(donnees_test)
print(f"Résultat final : {final}")