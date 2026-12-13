
from tkinter import *
from tkinter import messagebox

from words_in_proteome import read_words
from words_in_proteome import read_sequences
from words_in_proteome import search_words_in_proteomeV1
from words_in_proteome import search_words_in_proteomeV2
from words_in_proteome import find_most_frequent_word


# Fonction pour lancer l'analyse
def analyser():

    mots = read_words("english-common-words.txt")
    sequences = read_sequences("human-proteome.fasta")

    # Partie 4
    resultat1 = search_words_in_proteomeV1(mots, sequences)
    mot1, nombre1, pourcentage = find_most_frequent_word(
        resultat1, len(sequences)
    )

    # Partie 5
    resultat2 = search_words_in_proteomeV2(mots, sequences)
    mot2, nombre2, pourcentage2 = find_most_frequent_word(resultat2)

    # Preparation des resultats
    texte = "DONNEES ANALYSEES\n"
    texte += "Nombre de mots : " + str(len(mots)) + "\n"
    texte += "Nombre de sequences : " + str(len(sequences)) + "\n\n"

    texte += "PRESENCE DANS LES SEQUENCES\n"
    texte += "Mot le plus frequent : " + mot1 + "\n"
    texte += "Nombre de sequences : " + str(nombre1) + "\n"
    texte += "Pourcentage : " + str(round(pourcentage, 2)) + " %\n\n"

    texte += "NOMBRE TOTAL D'OCCURRENCES\n"
    texte += "Mot le plus frequent : " + mot2 + "\n"
    texte += "Nombre total d'occurrences : " + str(nombre2)

    # Affichage des resultats
    L3.config(text=texte)

    messagebox.showinfo("Analyse", "Analyse terminee avec succes !")


# Creation de la fenetre
main = Tk()
main.title("Analyse du proteome humain")
main.configure(bg="#F0F4F8")

# Titre principal
L1 = Label(
    main,
    text="ANALYSE DU PROTEOME HUMAIN",
    font=("Arial", 18, "bold"),
    bg="#17365D",
    fg="white",
    bd=5
)
L1.pack()

# Description
L2 = Label(
    main,
    text="Recherche des mots anglais dans les sequences proteiques",
    font=("Arial", 11),
    bg="#F0F4F8",
    fg="#444444"
)
L2.pack()

# Bouton
B = Button(
    main,
    text="Lancer l'analyse",
    command=analyser,
    font=("Arial", 12, "bold"),
    bg="#2874A6",
    fg="white",
    bd=4
)
B.pack()

# Label pour afficher les resultats
L3 = Label(
    main,
    text="Les resultats apparaitront ici apres l'analyse.",
    font=("Arial", 11),
    bg="white",
    fg="#333333",
    bd=5,
    justify=LEFT
)
L3.pack()

# Lancement de l'interface
main.mainloop()
