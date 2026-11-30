"""tp06_ventes : analyse des ventes hebdomadaires de la boutique."""

Vente = tuple[str, str, str, int, int]  # (jour, client, article, quantite, prix_unitaire)

SEUIL_VENTE_IMPORTANTE: int = 3000
JOURS_FIDELITE: list[str] = ["mardi", "mercredi"]


def creer_ventes() -> list[Vente]:
    """Renvoie la liste des ventes de la semaine."""
    return [
        ("lundi", "Oumarou", "riz", 5, 600),
        ("lundi", "Mariama", "sucre", 2, 850),
        ("mardi", "Oumarou", "huile", 1, 1500),
        ("mardi", "Farida", "riz", 10, 600),
        ("mercredi", "Mariama", "riz", 3, 600),
        ("mercredi", "Oumarou", "sucre", 4, 850),
        ("jeudi", "Hamza", "lait", 6, 500),
        ("jeudi", "Farida", "huile", 2, 1500),
        ("vendredi", "Oumarou", "lait", 2, 500),
        ("vendredi", "Mariama", "huile", 1, 1500),
    ]



def chiffre_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total vendu pour chaque article."""
    totaux: dict[str, int] = {}
    for _, _, article, quantite, prix in ventes:
        totaux[article] = totaux.get(article, 0) + quantite * prix
    return totaux


def chiffre_par_client(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le montant total dépensé par chaque client."""
    totaux: dict[str, int] = {}
    for _, client, _, quantite, prix in ventes:
        totaux[client] = totaux.get(client, 0) + quantite * prix
    return totaux


def articles_par_client(ventes: list[Vente]) -> dict[str, list[str]]:
    """Renvoie, pour chaque client, la liste triée sans doublon de ses articles."""
    achats: dict[str, set[str]] = {}
    for _, client, article, _, _ in ventes:
        achats.setdefault(client, set()).add(article)
    return {client: sorted(articles) for client, articles in achats.items()}




def clients_du_jour(ventes: list[Vente], jour: str) -> set[str]:
    """Renvoie l'ensemble des clients venus ce jour-là."""
    return {client for j, client, _, _, _ in ventes if j == jour}


def clients_fideles(ventes: list[Vente], jours: list[str]) -> set[str]:
    """Renvoie l'ensemble des clients venus chacun des jours de la liste."""
    if not jours:
        return set()
    fideles = clients_du_jour(ventes, jours[0])
    for jour in jours[1:]:
        fideles &= clients_du_jour(ventes, jour)
    return fideles



def ventes_importantes(ventes: list[Vente], seuil: int) -> list[Vente]:
    """Renvoie les ventes dont le montant dépasse le seuil."""
    return [v for v in ventes if v[3] * v[4] > seuil]


def articles_vendus(ventes: list[Vente]) -> set[str]:
    """Renvoie l'ensemble des articles vendus."""
    return {v[2] for v in ventes}


def prix_par_article(ventes: list[Vente]) -> dict[str, int]:
    """Renvoie le dictionnaire article -> prix unitaire."""
    return {v[2]: v[4] for v in ventes}


def meilleur_client(ventes: list[Vente]) -> str:
    """Renvoie le nom du client qui a le plus dépensé."""
    totaux = chiffre_par_client(ventes)
    return max(totaux, key=totaux.get)




def main() -> None:
    """Affiche les résultats de l'analyse des ventes."""
    ventes = creer_ventes()

    print("=== Chiffre d'affaires par article (FCFA), du plus élevé au plus faible ===")
    par_article = chiffre_par_article(ventes)
    for article, montant in sorted(par_article.items(), key=lambda p: p[1], reverse=True):
        print(f"  {article:<8} : {montant:>6}")

    meilleur = meilleur_client(ventes)
    montant_meilleur = chiffre_par_client(ventes)[meilleur]
    print(f"\nMeilleur client : {meilleur} ({montant_meilleur} FCFA)")

    print("\n=== Articles achetés par client ===")
    for client, articles in articles_par_client(ventes).items():
        print(f"  {client:<8} : {', '.join(articles)}")

    fideles = clients_fideles(ventes, JOURS_FIDELITE)
    print(f"\nClients venus {' et '.join(JOURS_FIDELITE)} : {', '.join(sorted(fideles)) or 'aucun'}")


if __name__ == "__main__":
    main()
