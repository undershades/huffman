import sys
import os
from Arbre_Binaire import NoeudBinaire
from Huffman import NoeudHuffman
from data import traiter_fichier, chaine_vers_base2, ascii_vers_base2


# PARTIE 1 - Arbre Binaire

print("PARTIE 1 - Arbre Binaire")

g = NoeudBinaire('G', None, None)
f = NoeudBinaire('F', g, None)
e = NoeudBinaire('E', None, f)
d = NoeudBinaire('D', None, None)
c = NoeudBinaire('C', None, None)
b = NoeudBinaire('B', c, d)
a = NoeudBinaire('A', b, e)

print("\nAffichage de l'arbre")
print(a)

print("Hauteur")
print("Hauteur :", a.hauteur())

print("\nParcours")
print("Prefixe :", a.parcours_prefixe()) # racine, gauche,droite
print("Suffixe :", a.parcours_suffixe()) # gauche, droite, racine
print("Infixe  :", a.parcours_infixe()) # gauche, racine, droite
print("Largeur :", a.parcours_largeur()) # parcours niveau par niveau

print("\nTests booleens")
print("a est vide ?   ", a.est_vide())
print("a est feuille ?", a.est_feuille())
print("c est feuille ?", c.est_feuille())
print("a a gauche ?   ", a.a_gauche())
print("e a gauche ?   ", e.a_gauche())

print("\nAjout dans un arbre binaire de recherche")
racine = NoeudBinaire(5)
for v in [3, 7, 1, 4, 6, 8]:
    racine.ajout(v)
print("Infixe :", racine.parcours_infixe())
print(racine)


# PARTIE 2 - Arbre de Huffman (test rapide)

print("PARTIE 2 - Arbre de Huffman")

s = "bonjourbonsoir"
print(f"\nChaine de test : \"{s}\"")

print("\nEncodage ASCII avant compression")
print("Binaire ASCII :", chaine_vers_base2(s))

print("\nEffectifs des caracteres")
effectifs = NoeudHuffman.compter_caracteres(s)
for car, nb in sorted(effectifs.items(), key=lambda x: -x[1]):
    print(f"  '{car}' : {nb}")

print("\nConstruction de l'arbre")
arbre = NoeudHuffman.construire(s)
print(arbre)

print("Codes de Huffman")
codes = arbre.calculer_codes()
for car, code in sorted(codes.items()):
    print(f"  '{car}' -> {code}")

print("\nCompression")
compresse = arbre.compresser(s)
print(f"Chaine originale  : {s}")
print(f"Chaine compressee : {compresse}")
print(f"Taille originale  : {len(s) * 8} bits")
print(f"Taille compressee : {len(compresse)} bits")
gain = round((1 - len(compresse) / (len(s) * 8)) * 100, 1)
print(f"Gain de compression : {gain}%")

print("\nDecompression")
decompresse = arbre.decompresser(compresse)
print(f"Chaine decompressee    : {decompresse}")
print(f"Identique a l'original : {s == decompresse}")


# PARTIE 3 - Compression de fichiers texte

print("PARTIE 3 - Compression de fichiers")

# On vérifie qu'un dossier a bien été passé en paramètre
# Utilisation : python3 main.py input/
if len(sys.argv) < 2:
    print("Usage : python3 main.py input/input")

else:
    input_dir = sys.argv[1]

    # On vérifie que le dossier existe
    if not os.path.isdir(input_dir):
        print(f"Erreur : le dossier '{input_dir}' n'existe pas.")
    else:
        # On parcourt tous les fichiers du dossier
        fichiers = [f for f in os.listdir(input_dir) if f.endswith('.txt')]

        if len(fichiers) == 0:
            print(f"Aucun fichier .txt trouve dans '{input_dir}'.")
        else:
            # Liste pour stocker les résultats
            resultats = []
            
            for nom_fichier in fichiers:
                chemin = os.path.join(input_dir, nom_fichier)
                # On récupère les stats de compression
                stats = traiter_fichier(chemin)
                
                # On ajoute le résultat avec le nom du fichier
                resultats.append({
                    'nom': nom_fichier,
                    'taille_init': stats['taille_init'],
                    'taille_comp': stats['taille_comp'],
                    'gain': stats['gain']
                })
            
            # Sauvegarde des résultats dans un CSV
            from data import sauvegarder_resultats, sauvegarder_rapport_txt
            # Génère le CSVcd
            sauvegarder_resultats(resultats)

            # Génère le TXT
            sauvegarder_rapport_txt(resultats)