def calculatrice(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b != 0:
            return a / b
        else: 
            return "Erreur : division par zéro"
    else:
            return "operateur invalide"
a = float(input("Nombre 1 : "))
b = float(input("Nombre 2 : "))
op = input("Opérateur (+ - * /) : ")
resultat = calculatrice(a, b, op)
print("Resultat :", resultat)

