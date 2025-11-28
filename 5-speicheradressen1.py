# Zwei Listen mit gleichem Inhalt
liste1 = ["Apfel", "Banane", "Mango"]
liste2 = ["Apfel", "Banane", "Mango"]

# Speicheradressen herausfinden
adresse1 = id(liste1)
adresse2 = id(liste2)

# Specheradressen anzeigen
print(f"Liste 1 bei {adresse1}")
print(f"Liste 2 bei {adresse2}")

# Prüfen, ob die beiden Listen identisch sind
if liste1 is liste2:
    print("identisch")
else:
    print("nicht identisch")