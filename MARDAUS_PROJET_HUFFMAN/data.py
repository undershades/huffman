import os
import sys
from unidecode import unidecode
from Huffman import NoeudHuffman


def ascii_vers_base2(c):
    # Convertit un caractère en sa représentation binaire sur 8 bits
    # ord(c) donne la valeur ASCII du caractère (ex: 'a' -> 97)
    # bin() convertit en binaire avec le préfixe '0b' (ex: '0b1100001')
    # [2:] enlève le '0b' au début
    # zfill(8) complète avec des zéros à gauche pour avoir 8 bits
    return bin(ord(c)).replace('0b', '').zfill(8)


def chaine_vers_base2(s):
    # Convertit toute une chaîne en binaire
    # On appelle ascii_vers_base2 sur chaque caractère et on colle tout
    resultat = ""
    for c in s:
        resultat += ascii_vers_base2(c)
    return resultat


def lire_fichier(chemin):
    # Ouvre et lit un fichier texte
    # encoding='utf-8' pour lire les accents correctement
    with open(chemin, 'r', encoding='utf-8') as f:
        contenu = f.read()
    # unidecode enlève les accents et caractères non-ASCII
    # ex: 'été' -> 'ete'
    return unidecode(contenu)


def traiter_fichier(chemin):
    # Traite un fichier texte complet avec Huffman
    # et affiche les résultats

    print(f"Fichier {chemin} charge.")

    # On lit le fichier et on enlève les accents
    texte = lire_fichier(chemin)

    # On calcule la taille initiale en bits (1 caractère ASCII = 8 bits)
    taille_initiale = len(texte) * 8
    print("Encodage du texte en ASCII OK.")

    # On construit l'arbre de Huffman adapté à ce texte
    print("Construction de l'arbre de Huffman. Compression du texte.")
    arbre = NoeudHuffman.construire(texte)
    print("Construction de l'arbre OK. Compression OK.")

    # On compresse le texte avec l'arbre , chaque caract par huff
    compresse = arbre.compresser(texte)
    taille_compressee = len(compresse)

    # On affiche les résultats
    print(f"Taille initiale   : {taille_initiale} bits")
    print(f"Taille compressee : {taille_compressee} bits")
    gain = round((1 - taille_compressee / taille_initiale) * 100, 1)
    print(f"Gain              : {gain}%")
    print()

     # Retourne les statistiques
    return {
        'taille_init': taille_initiale,
        'taille_comp': taille_compressee,
        'gain': gain
    }

def sauvegarder_resultats(resultats, fichier_sortie="resultats_compression.csv"):
    """
    Sauvegarde les résultats de compression dans un fichier CSV
    
    Args:
        resultats: liste de dictionnaires contenant les stats de compression
        fichier_sortie: nom du fichier CSV à créer
    """
    with open(fichier_sortie, 'w', encoding='utf-8') as f:
        # En-tête du CSV
        f.write("Fichier,Taille initiale (bits),Taille compressee (bits),Gain (%)\n")
        
        # Données
        for r in resultats:
            f.write(f"{r['nom']},{r['taille_init']},{r['taille_comp']},{r['gain']}\n")
    
    print(f"\n Resultats sauvegardes dans '{fichier_sortie}'")

def sauvegarder_rapport_txt(resultats, fichier_sortie="rapport_compression.txt"):
    with open(fichier_sortie, 'w', encoding='utf-8') as f:
        f.write("=" * 60 + "\n")
        f.write("      RAPPORT DE COMPRESSION HUFFMAN\n")
        f.write("=" * 60 + "\n\n")
        for r in resultats:
            f.write(f"Fichier : {r['nom']}\n")
            f.write(f"  - Taille initiale   : {r['taille_init']} bits\n")
            f.write(f"  - Taille compressée : {r['taille_comp']} bits\n")
            f.write(f"  - Gain de place     : {r['gain']}%\n")
            f.write("-" * 30 + "\n")
    print(f" Rapport texte sauvegarde dans '{fichier_sortie}'")