# --- IMPORTS ---
from tkinter import *
from tkinter import font as tkFont
from PIL import Image, ImageTk

# --- FONCTIONS ---
def afficher_jeu():
    frame_accueil.pack_forget()  # On cache le frame (page) d'accueil
    frame_jeu.pack(pady=50)      # On affiche le frame du jeu, avec un peu d’espace au-dessus

def valider_choix():
    choix = [var1.get(), var2.get(), var3.get()]  # On récupère les 3 valeurs sélectionnées dans les menus déroulants
    print("Choix du joueur :", choix)             # On les affiche dans la console (on les utilisera plus tard pour comparer)
    # Plus tard, on pourra les comparer à la combinaison secrète ici

# --- FENÊTRE PRINCIPALE ---
fenetre = Tk()                          # création fenêtre principale
fenetre.title("Jeu du Mastermind")      # titre de la fenêtre
fenetre.geometry("640x480")  # On fixe la taille de la fenêtre
fenetre.resizable(False, False)   # L'utilisateur ne peut pas redimensionner la fenêtre
fenetre.configure(bg="black")           # couleur fond fenêtre

# --- PAGE D’ACCUEIL ---
frame_accueil = Frame(fenetre, bg="black")  # création conteneur pour la page d’accueil
frame_accueil.pack(fill="both", expand=True)  # il remplit toute la fenêtre et s'adapte si redimensionnement

pixel_font = tkFont.Font(family="Pixel Emulator", size=16)

image_originale = Image.open("mastermind.png")         # On ouvre l'image
image_redim = image_originale.resize((640, 480))        # On redimensionne (largeur, hauteur)
bg = ImageTk.PhotoImage(image_redim)                    # On convertit pour Tkinter
label_photo = Label(frame_accueil, image=bg)
label_photo.place(x=0, y=0, relwidth=1, relheight=1)    # L’image remplit toute la zone du frame

label_titre = Label(frame_accueil, text="Bienvenue dans le jeu du Mastermind", font=pixel_font, fg="white", bg="black")
label_titre.pack(pady=30)  # marge verticale de 30 pixels


btn_jouer = Button(frame_accueil, text="Jouer", font=("Poppins", 14), bg="white", fg="black", command=afficher_jeu)
btn_jouer.pack(pady=40)  # marge verticale de 40 pixels

# --- PAGE DU JEU ---
frame_jeu = Frame(fenetre, bg="black")  # création conteneur pour la page du jeu

label_jeu = Label(frame_jeu, text="Choisis ta combinaison :", font=("Poppins", 16), fg="white", bg="black")
label_jeu.pack(pady=20)  # marge verticale de 20 pixels

# --- Liste des couleurs disponibles ---
couleurs = ["Rouge", "Vert", "Bleu", "Jaune", "Magenta", "Orange"] # Les couleurs que le joueur peut choisir

# --- Variables qui stockent les choix du joueur ---
var1 = StringVar(value=couleurs[0])
var2 = StringVar(value=couleurs[0])
var3 = StringVar(value=couleurs[0])

# --- Création des menus déroulants ---
menu1 = OptionMenu(frame_jeu, var1, *couleurs)  # 1er menu lié à var1
menu2 = OptionMenu(frame_jeu, var2, *couleurs)  # 2e menu lié à var2
menu3 = OptionMenu(frame_jeu, var3, *couleurs)  # 3e menu lié à var3

# On affiche les 3 menus côte à côte
for menu in (menu1, menu2, menu3):
    menu.config(font=("Poppins", 12))  # Police pour le texte dans les menus
    menu.pack(side=LEFT, padx=15, pady=10)  # Affichage horizontal (LEFT)

# --- Bouton pour valider les choix ---
btn_valider = Button(frame_jeu, text="Valider", font=("Poppins", 14), bg="white", fg="black", command=valider_choix)
btn_valider.pack(pady=40)  # marge verticale de 40 pixels

# --- LANCEMENT DE L’APPLICATION ---
fenetre.mainloop()  # garde la fenêtre ouverte jusqu’à ce que l’utilisateur la ferme
