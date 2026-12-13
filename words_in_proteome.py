def read_words(nom_fichier):
    fichier = open(nom_fichier, "r")

    mots = []

    for ligne in fichier:
        mot = ligne.strip()

        if len(mot) >= 3:
            mots.append(mot.upper())

    fichier.close()

    return mots

def read_sequences(nom_fichier):
    fichier = open(nom_fichier, "r")

    sequences = {}
    identifiant = ""
    sequence = ""

    for ligne in fichier:
        ligne = ligne.strip()

        if ligne.startswith(">"):

            if identifiant != "":
                sequences[identifiant] = sequence

            identifiant = ligne.split("|")[1]
            sequence = ""

        else:
            sequence = sequence + ligne

    if identifiant != "":
        sequences[identifiant] = sequence

    fichier.close()

    return sequences

#question 2:avant modification

def search_words_in_proteomeV1(mots, sequences):

    resultat = {}

    for mot in mots:

        compteur = 0

        for identifiant in sequences:

            if mot in sequences[identifiant]:
                compteur = compteur + 1

        resultat[mot] = compteur

        print(mot, "found in", compteur, "sequences")

    return resultat

def find_most_frequent_word(resultat, nombre_sequences=None):

    mot_max = ""
    nombre_max = 0
    pourcentage = None

    for mot in resultat:

        if resultat[mot] > nombre_max:
            nombre_max = resultat[mot]
            mot_max = mot

    print("Mot le plus frequent :", mot_max)
    print("Nombre :", nombre_max)

    if nombre_sequences != None:
        pourcentage = (nombre_max / nombre_sequences) * 100
        print("Pourcentage :", pourcentage, "%")

    return mot_max, nombre_max , pourcentage

def search_words_in_proteomeV2(mots, sequences):

    resultat = {}

    for mot in mots:

        compteur = 0

        for identifiant in sequences:

            compteur = compteur + sequences[identifiant].count(mot)

        resultat[mot] = compteur

        print(mot, "found", compteur, "times")

    return resultat