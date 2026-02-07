import random

secret = random.randint(10, 20)
essai = 0

while essai != secret:
    try:
        essai = int(input("Devinez le nombre  : "))
        if essai < secret:
            print("Trop petit")
        elif essai > secret:
            print("Trop grand")
    except ValueError:
        print("Veuillez entrer un nombre valide")

print("Bravo ! Le nombre était", secret)

