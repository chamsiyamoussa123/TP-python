1-File "c:\Users\HP\tp02_ticket\main.py", line 7, in <module>
    prix_unitaire = int(input("Prix unitaire (FCFA) : "))
ValueError: invalid literal for int() with base 10: '850,5'(Saisie de 850,5 pour le prix : le programme plante, car int() n'accepte ni la virgule ni un nombre décimal)

2- 2. Sans int(...) autour de la quantité  avec la saisie 6 : le programme ne s'arrête pas à la saisie, car input() renvoie toujours une chaîne, ici "6", et Python accepte 850 * "6". C'est une répétition de chaîne qui donne "666…6" (850 fois). Aucune erreur n'apparaît donc sur la ligne montant_brut = prix * quantite, et montant_brut est un texte.