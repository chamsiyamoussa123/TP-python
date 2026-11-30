SEUIL_REMISE_1 = 50_000
TAUX_REMISE_1 = 0.10
SEUIL_REMISE_2 = 20_000
TAUX_REMISE_2 = 0.05
TAUX_FRAIS_MOBILE = 0.01

total = 0
nb_articles = 0

while True:
    nom = input("Nom de l'article (vide pour terminer) : ")
    if nom == "":
        break
    prix = float(input("Prix unitaire : "))
    quantite = int(input("Quantité : "))
    if prix <= 0 or quantite <= 0:
        print("Prix ou quantité invalide, article ignoré.")
        continue
    montant = prix * quantite
    total += montant
    nb_articles += 1
    print(f"{nom:<15}{quantite:>5}{prix:>12.0f}{montant:>12.0f}")

if total >= SEUIL_REMISE_1:
    remise = total * TAUX_REMISE_1
elif total >= SEUIL_REMISE_2:
    remise = total * TAUX_REMISE_2
else:
    remise = 0

net = total - remise

while True:
    mode = input("Mode de paiement (E/M/C) : ").upper()
    if mode in ("E", "M", "C"):
        break

frais = 0
match mode:
    case "E":
        pass
    case "M":
        frais = net * TAUX_FRAIS_MOBILE
    case "C":
        print("Montant inscrit au cahier du client.")

net_a_payer = net + frais

print(f"Articles : {nb_articles}")
print(f"Montant brut : {total:.0f}")
print(f"Remise : {remise:.0f}")
print(f"Frais : {frais:.0f}")
print(f"Net à payer : {net_a_payer:.0f}")