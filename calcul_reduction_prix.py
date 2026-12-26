try:
    prix_initial = float(input("Prix du produit (€) : "))
except ValueError:
    print("Saisie invalide pour le prix.")
    exit(1)

if prix_initial <= 0:
    print("Erreur : le prix doit être supérieur à 0.")
    exit(1)

statut = input("Êtes-vous étudiant ? (o/n) : ").strip().lower()
fidelite_str = input("Fidélité (en années) : ").strip()

try:
    fidelite = int(fidelite_str)
except ValueError:
    print("Saisie invalide pour la fidélité.")
    exit(1)

reduction = 0.0

if statut == "o":
    remise_etudiant = prix_initial * 0.10
    reduction += remise_etudiant
    print(f"Réduction étudiant (10 %) : -{remise_etudiant:.2f} €")

if fidelite >= 5:
    remise_fidelite = prix_initial * 0.15
    reduction += remise_fidelite
    print(f"Réduction fidélité (15 %) : -{remise_fidelite:.2f} €")

if prix_initial > 100:
    reduction += 5.0
    print("Réduction fixe (> 100 €) : -5.00 €")

prix_final = prix_initial - reduction

if prix_final < 0:
    prix_final = 0.0

print("-" * 30)
print(f"Réduction totale : {reduction:.2f} €")
print(f"Prix final : {prix_final:.2f} €")