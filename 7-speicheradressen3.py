# Zwei Listen mit gleichem Inhalt
liste1 = ["Apfel", "Banane", "Mango"]
liste2 = ["Apfel", "Banane", "Mango"]

# Liste2 erhält Liste1
liste2 = liste1

# Speicheradressen anzeigen
print(f"Liste 1 bei {id(liste1)}")
print(f"Liste 2 bei {id(liste2)}")
# Anzeigen, ob die Speicheradressen gleich sind
print(f"Speicheradressen identisch: {id(liste1) == id(liste2)}")