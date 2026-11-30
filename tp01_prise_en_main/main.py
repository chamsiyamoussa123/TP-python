nom = "Moussa"
note_cc = 14.0
note_projet = 16.0
note_examen = 12.0

moyenne = 0.2 * note_cc + 0.2 * note_projet + 0.6 * note_examen

print(f"Étudiant : {nom})
print(f"Moyenne pondérée : {moyenne:.2f}")
if moyenne >= 10:
    print("Module validé")
else:
    print("Module non validé")
