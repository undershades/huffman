 # Import du NoeudBinaire
from Arbre_Binaire import NoeudBinaire

class NoeudHuffman(NoeudBinaire):

    # On crée une version spéciale d'un nœud d'arbre.
    # On va stocker dans chaque nœud le texte, le nombre d'apparitions.


    def __init__(self, chaine, poids, gauche=None, droit=None):
        # On appelle le constructeur de base pour ranger le texte et le poids
        super().__init__((chaine, poids), gauche, droit)

    # Outils pour lire les données

    def get_chaine(self):
        # On récupère juste le texte qui est le premier élément du paquet
        return self._valeur[0]

    def get_poids(self):
        # On récupère juste le chiffre qui est le deuxième élément du paquet
        return self._valeur[1]

    # Création de l'arbre

    @staticmethod
    def compter_caracteres(s):

        # On compte combien de fois chaque lettre apparaît dans la phrase.

        effectifs = {}
        for c in s:
            if c in effectifs:
                # Si on connaît déjà la lettre, on ajoute 1
                effectifs[c] += 1
            else:
                # Si c'est la première fois, on commence à 1
                effectifs[c] = 1
        return effectifs

    @staticmethod
    def construire(s):

        # On assemble ici l'arbre complet avec Huffman.

        # On commence par faire le compte des lettres
        effectifs = NoeudHuffman.compter_caracteres(s)

        # On crée une petite feuille/nœud seul pour chaque lettre trouvée
        liste = [NoeudHuffman(c, e) for c, e in effectifs.items()]

        # Si il y a qu'une seule lettre différente dans tout le texte
        if len(liste) == 1:
            feuille = liste[0]
            # On crée un arbre avec un parent artificiel pour que ça marche
            return NoeudHuffman(
                feuille.get_chaine(),
                feuille.get_poids(),
                gauche=feuille
            )

        # On fusionne les morceaux jusqu'à ce qu'il n'en reste qu'un
        while len(liste) > 1:
            # On trie pour toujours prendre les deux plus petits poids en premier
            liste.sort(key=lambda n: (n.get_poids(), n.get_chaine()))

            # On prend les deux nœuds les plus légers
            gauche = liste.pop(0)
            droit = liste.pop(0)

            # On les assembler pour créer un nouveau nœud parent
            nouveau = NoeudHuffman(
                chaine=gauche.get_chaine() + droit.get_chaine(),
                poids=gauche.get_poids() + droit.get_poids(),
                gauche=gauche,
                droit=droit
            )
            # On remet ce nouveau bloc dans la liste pour continuer
            liste.append(nouveau)

        # Le seul élément restant est la racine de l'arbre
        return liste[0]

    # La création des codes par rapport au 0 et les 1

    def calculer_codes(self, code_courant=""):

        #On parcourt tout l'arbre pour donner un code binaire à chaque lettre
        #Gauche = 0, Droite = 1.

        if self.est_feuille():
            # Si on est sur une lettre on lui donnera le chemin parcouru
            return {self.get_chaine(): code_courant if code_courant else "0"}

        codes = {}
        # On descend à gauche en ajoutant un 0
        if self.a_gauche():
            codes.update(self.get_gauche().calculer_codes(code_courant + "0"))
        # On descend à droite en ajoutant un 1
        if self.a_droit():
            codes.update(self.get_droit().calculer_codes(code_courant + "1"))
        return codes

    # Transformer le texte en binaire

    def compresser(self, s):

        # On traduit chaque lettre en une suite de 0 et 1 grâce à l'arbre

        codes = self.calculer_codes()
        compresse = ""
        for c in s:
            # On cherche le code de la lettre et on l'ajoute à la suite
            compresse += codes[c]
        return compresse

    # Transformer le binaire en texte

    def decompresser(self, chaine_compressee):

       # On suit les 0 et les 1 dans l'arbre pour retrouver les lettres originales

        chaine_decodee = ""
        noeud_courant = self

        for bit in chaine_compressee:
            # Si on a 0 on va à gauche et si on a 1 on va à droite
            if bit == '0':
                noeud_courant = noeud_courant.get_gauche()
            else:
                noeud_courant = noeud_courant.get_droit()

            # Si on arrive sur une feuille , on va trouvé une lettre
            if noeud_courant.est_feuille():
                chaine_decodee += noeud_courant.get_chaine()
                # On repart du sommet pour la lettre suivante
                noeud_courant = self

        return chaine_decodee


# Zone de test

if __name__ == "__main__":

    # On choisit la phrase qu'on veut compresser
    s = "bonjourbonsoir"

    print("Construction de l'arbre de Huffman")
    
    # On crée l'arbre basé sur notre phrase
    arbre = NoeudHuffman.construire(s)
    
    print(arbre)

    print("Codes de Huffman")
    
    # On génère le dictionnaire qui dit quelle lettre correspond à quel code binaire
    codes = arbre.calculer_codes()
    
    # On trie et on affiche chaque lettre avec son nouveau code
    for car, code in sorted(codes.items()):
        print(f"  '{car}' -> {code}")

    print("\nCompression")
    
    # On transforme la phrase en une longue suite de 0 et de 1
    compresse = arbre.compresser(s)
    
    print(f"Chaine originale  : {s}")
    print(f"Chaine compressee : {compresse}")
    
    # On calcule le poids de départ
    taille_init = len(s) * 8
    
    # On compte combien de bits prend notre version compressée
    taille_comp = len(compresse)
    
    # On calcule le pourcentage de place gagnée avec le produit en croix
    gain = round((1 - taille_comp / taille_init) * 100, 1)
    
    # On affiche les statistiques de poids, avant / après
    print(f"Taille originale  : {taille_init} bits")
    print(f"Taille compressee : {taille_comp} bits")
    
    # On affiche le pourcentage final pour voir si c'était efficace
    print(f"Gain de compression : {gain}%")

    print("\nDecompression")
    
    # On redonne la suite de 0 et 1 à l'arbre pour qu'il retrouve les lettres
    decompresse = arbre.decompresser(compresse)
    
    # On affiche le texte qu'on a récupéré
    print(f"Chaine decompressee     : {decompresse}")
    
    # On vérifie si le texte retrouvé est exactement le même que celui du début
    print(f"Identique a l'original : {s == decompresse}")