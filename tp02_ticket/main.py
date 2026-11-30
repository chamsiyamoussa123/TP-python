BOUTIQUE = "ALIMENTATION AL BARAKA"
TAUX_REMISE = 5  # en %, remise accordée aux clients fidèles
LARGEUR = 36

client = input("Nom du client : ").strip().title()
article = input("Article : ").strip().upper()
prix_unitaire = int(input("Prix unitaire (FCFA) : "))
quantite =int(input("Quantite:"))
montant_brut=quantite * prix_unitaire
remise = round(montant_brut * TAUX_REMISE / 100)
net_a_payer = montant_brut - remise

print("=" * LARGEUR)
print(f"{BOUTIQUE:^{LARGEUR}}")
print("=" * LARGEUR)
print(f"Client : {client}")
print("-" * LARGEUR)
print(f"{'Article':<14}: {article:>20}")
print(f"{'Prix unitaire':<14}: {str(prix_unitaire) + ' FCFA':>20}")
print(f"{'Quantité':<14}: {quantite:>20}")
print(f"{'Montant brut':<14}: {str(montant_brut) + ' FCFA':>20}")
print(f"{'Remise (' + str(TAUX_REMISE) + ' %)':<14}: {str(remise) + ' FCFA':>20}")
print("=" * LARGEUR)
print(f"{'NET À PAYER':<14}: {str(net_a_payer) + ' FCFA':>20}")
print("=" * LARGEUR)
print("Jazakoumoullahou Khayran !")

