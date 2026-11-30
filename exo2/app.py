
# Import json library (Slide 33)
import json


# Add money to an account (deposer)
# Function declaration (Slide 40)
# dictionary update (Slide 31)
# if condition (slide 35)
# operators (slide 34)
def deposer(c: dict, somme: float):
    if somme > 0:
        c["solde"] = c["solde"] + somme

    resultat = {
        "compte": c["nom"],
        "solde": c["solde"]
    }

    return json.dumps(resultat)


# Withdraw money from an account(retirer)
# Function declaration (Slide 40)
# dictionary update (Slide 31)
# if condition (slide 35)
# operators (slide 34)
def retirer(c: dict, somme: float):
    if somme > 0 and somme <= c["solde"]:
        c["solde"] = c["solde"] - somme

    resultat = {
        "compte": c["nom"],
        "solde": c["solde"]
    }

    return json.dumps(resultat)


# Calculate and display the total balance(afficher)
# Function declaration (Slide 40)
# var declaration (slide 24)
# for loop (slide 38)
# print(slide 16)
def afficher(c: list):
    total = 0

    for compte in c:
        total = total + compte["solde"]

    print(total)

    resultat = {"total": total}
    return json.dumps(resultat)


# Return accounts with balance >= 1000
# Function declaration (Slide 40)
# for loop (slide 38)
# List (Slide 26)
def filtre1000(c: list):
    comptes_filtres = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in c if compte["solde"] >= 1000
    ]

    return json.dumps(comptes_filtres)


# Sort accounts from highest to lowest balance
# sorted function
# function anonymes lambda (Slide 42)
def trier_comptes(c: list):
    comptes_tries = sorted(c, key=lambda x: x["solde"], reverse=True)

    resultat = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in comptes_tries
    ]

    return json.dumps(resultat)


# Main program
# Main entry (Slide 55)
# List (Slide 26)
# print(slide 16)
if __name__ == "__main__":
    C = [
        {"nom": "compte1", "solde": 500},
        {"nom": "compte2", "solde": 3000},
        {"nom": "compte3", "solde": 800}
    ]

    print(deposer(C[0], 500))
    print(retirer(C[2], 200))
    print(afficher(C))
    print(filtre1000(C))
    print(trier_comptes(C))