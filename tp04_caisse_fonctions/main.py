
SEUIL_REMISE_10 = 50_000
SEUIL_REMISE_5 = 20_000
TAUX_REMISE_10 = 0.10
TAUX_REMISE_5 = 0.05
TAUX_FRAIS_MOBILE = 1  # en pourcentage
LARGEUR = 36



def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise selon le montant : 0.10, 0.05 ou 0.

    10 % à partir de 50 000 FCFA, 5 % à partir de 20 000 FCFA, 0 sinon.
    """
    if montant >= SEUIL_REMISE_10:
        return TAUX_REMISE_10
    if montant >= SEUIL_REMISE_5:
        return TAUX_REMISE_5
    return 0.0


def calculer_remise(montant: int) -> int:
    """Renvoie la remise en francs entiers (partie entière), selon le montant."""
    taux = calculer_taux_remise(montant)
    # round(..., 6) élimine les erreurs de flottants (ex. 254.99999999) avant int().
    return int(round(montant * taux, 6))


def calculer_frais(net: int, mode: str) -> int:
    """Renvoie les frais en francs : 1 % du net pour le paiement mobile ("M"), 0 sinon."""
    if mode == "M":
        return net * TAUX_FRAIS_MOBILE // 100
    return 0


def formater_montant(montant: int) -> str:
    """Renvoie le montant avec une espace entre les milliers, suivi de « FCFA ».

    Exemple : 5100 -> "5 100 FCFA".
    """
    return f"{montant:,}".replace(",", " ") + " FCFA"



def saisir_entier_positif(message: str) -> int:
    """Demande un entier tant que la saisie n'est pas un entier strictement positif."""
    while True:
        saisie = input(message).strip()
        try:
            valeur = int(saisie)
        except ValueError:
            print("Veuillez saisir un nombre entier.")
            continue
        if valeur <= 0:
            print("La valeur doit être strictement positive.")
            continue
        return valeur


def saisir_mode_paiement() -> str:
    """Demande le mode de paiement et renvoie "E", "M" ou "C" (casse ignorée)."""
    mode = input("Mode de paiement (E = espèces, M = mobile, C = crédit) : ")
    mode = mode.strip().upper()
    while mode not in ("E", "M", "C"):
        mode = input("Réponse invalide. Choisissez E, M ou C : ").strip().upper()
    return mode


def afficher_ligne(article: str, quantite: int, prix_unitaire: int) -> None:
    """Affiche une ligne alignée du ticket : nom, quantité, prix unitaire, montant."""
    montant = prix_unitaire * quantite
    print(
        f"{article:<14}{quantite:>4} x "
        f"{formater_montant(prix_unitaire):>12} = "
        f"{formater_montant(montant):>13}"
    )


def afficher_recapitulatif(
    nb_articles: int,
    total_brut: int,
    remise: int,
    frais: int,
    net_a_payer: int,
    mode: str,
) -> None:
    """Affiche le bas du ticket : articles, brut, remise, frais, net à payer."""
    print("=" * LARGEUR)
    print(f"{'Nombre d\'articles':<18}: {nb_articles:>14}")
    print(f"{'Montant brut':<18}: {formater_montant(total_brut):>14}")
    print(f"{'Remise':<18}: {formater_montant(remise):>14}")
    print(f"{'Frais':<18}: {formater_montant(frais):>14}")
    print("-" * LARGEUR)
    print(f"{'NET À PAYER':<18}: {formater_montant(net_a_payer):>14}")
    print("=" * LARGEUR)
    if mode == "C":
        print("Montant inscrit au cahier du client.")



def main() -> None:
    """Enchaîne la saisie des articles, les calculs et l'affichage du ticket."""
    total_brut = 0
    nb_articles = 0

    while True:
        nom = input("Nom de l'article (vide pour terminer) : ").strip()
        if nom == "":
            break
        prix = saisir_entier_positif("Prix unitaire (FCFA) : ")
        quantite = saisir_entier_positif("Quantité : ")

        afficher_ligne(nom, quantite, prix)
        total_brut += prix * quantite
        nb_articles += 1

    if nb_articles == 0:
        print("Aucun article saisi : pas de ticket.")
        return

    remise = calculer_remise(total_brut)
    net = total_brut - remise
    mode = saisir_mode_paiement()
    frais = calculer_frais(net, mode)

    afficher_recapitulatif(nb_articles, total_brut, remise, frais, net + frais, mode)


if __name__ == "__main__":
    main()