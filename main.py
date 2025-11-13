#### Fonction secondaire
"""
    Tests de palindromes
"""
def ispalindrome(p):
    """
    Fonction qui retourne True si une chaîne de caractères est un palindrome et False sinon.
    Arg : p : chaîne de caractères à tester
     """
    p= p.lower()
    table = str.maketrans('çéèêëàô-,:!?\'','ceeeeao      ')
    table2 = str.maketrans('','',' ')
    p = p.translate(table)
    p = p.translate(table2)
    d = p[::-1]
    if d == p:
        return True
    return False

#### Fonction principale


def main():
    """
    Fonction principale qui teste la fonction ispalindrome avec plusieurs exemples.
    """

    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()
