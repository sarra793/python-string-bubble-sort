def long(chaine):
    compteur = 0
    for _ in chaine:
        compteur += 1
    return compteur

def tri(ch, n):
    echange = True
    while (echange == True) and (n != 1):
        echange = False
        for i in range(n - 1):
            if ch[i] > ch[i + 1]:
                echange = True
                # Échange ch[i] et ch[i+1] par reconstruction de la chaîne
                ch = ch[:i] + ch[i + 1] + ch[i] + ch[i + 2:]
        n = n - 1
    return ch

# Programme principal
ch = input("Donner une chaîne : ")
ch_len = long(ch) # Utilisation de long() pour obtenir la longueur initiale
print("Chaîne triée :", tri(ch, ch_len)) # Passage de la longueur en paramètre