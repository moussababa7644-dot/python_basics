mot_de_passe = input("Entrez un mot de passe : ")

if len(mot_de_passe) < 8:
    print("Mot de passe trop court (minimum 8 caractères)")
else:
    contient_chiffre = False

    for caractere in mot_de_passe:
        if caractere.isdigit():
            contient_chiffre = True
            break

    if contient_chiffre:
        print("Mot de passe valide")
    else:
        print("Le mot de passe doit contenir au moins un chiffre")
