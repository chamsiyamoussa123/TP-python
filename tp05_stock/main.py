SEUIL_VALIDATION = 10
SEUIL_RATTRAPAGE = 8

PROMOTION = [
    ("UIN-2024-0075", "Hama Maliki Rakiatou", 11.20),
    ("UIN-2024-0158", "Yacouba Tanko", 6.40),
    ("UIN-2024-0021", "Sita Halidou Aïcha", 18.50),
    ("UIN-2023-0210", "Abdoul Aziz Moussa", 15.80),
    ("UIN-2024-0092", "Kader Seyni", 9.30),
    ("UIN-2024-0137", "Adam Moussa Salima", 13.50),
]


def mention(moyenne: float) -> str:
    """Renvoie la mention correspondant à la moyenne."""
    if moyenne >= 16:
        return "Excellent"
    if moyenne >= 14:
        return "Bien"
    if moyenne >= 12:
        return "Assez bien"
    if moyenne >= 10:
        return "Passable"
    return "Insuffisant"


def classer(promotion: list[tuple]) -> list[tuple]:
    """Renvoie une nouvelle liste triée par moyenne décroissante."""
    return sorted(promotion, key=lambda r: r[2], reverse=True)


def afficher_classement(promotion: list[tuple]) -> None:
    """Affiche le tableau du classement."""
    print(f"{'Rang':<6}{'Matricule':<16}{'Nom':<24}{'Moyenne':>7}  Mention")
    print("-" * 70)
    for rang, (matricule, nom, moyenne) in enumerate(classer(promotion), start=1):
        print(f"{rang:<6}{matricule:<16}{nom:<24}{moyenne:>7.2f}  {mention(moyenne)}")


def afficher_statistiques(promotion: list[tuple]) -> None:
    """Affiche les statistiques de la promotion."""
    classement = classer(promotion)
    moyennes = [r[2] for r in promotion]
    effectif = len(promotion)
    meilleur = classement[0]
    dernier = classement[-1]
    valides = sum(1 for m in moyennes if m >= SEUIL_VALIDATION)
    rattrapages = sum(1 for m in moyennes if SEUIL_RATTRAPAGE <= m < SEUIL_VALIDATION)
    ajournes = effectif - valides - rattrapages

    lignes = [
        ("Effectif", f"{effectif}"),
        ("Moyenne de la classe", f"{sum(moyennes) / effectif:.2f}"),
        ("Meilleure moyenne", f"{meilleur[2]:.2f} ({meilleur[1]})"),
        ("Moyenne la plus basse", f"{dernier[2]:.2f} ({dernier[1]})"),
        ("Validés", f"{valides}"),
        ("Rattrapages", f"{rattrapages}"),
        ("Ajournés", f"{ajournes}"),
        ("Taux de réussite", f"{valides / effectif * 100:.1f}%"),
    ]
    for libelle, valeur in lignes:
        print(f"{libelle:<22}: {valeur}")


def main() -> None:
    """Affiche le classement puis les statistiques."""
    afficher_classement(PROMOTION)
    print()
    afficher_statistiques(PROMOTION)


if __name__ == "__main__":
    main()
