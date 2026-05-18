class NoeudBinaire:

    def __init__(self, valeur=None, gauche=None, droit=None):
        # Initialisation du nœud avec sa valeur et ses deux sous-arbres
        # Par défaut tous les attributs sont None (nœud vide)
        # Le _ devant les attributs signifie qu'ils sont privés
        self._valeur = valeur   # valeur stockée dans le nœud
        self._gauche = gauche   # sous-arbre gauche (objet NoeudBinaire ou None)
        self._droit = droit     # sous-arbre droit (objet NoeudBinaire ou None)

    # --- Getters : permettent de lire les attributs privés 

    def get_valeur(self):
        # Retourne la valeur du nœud courant
        return self._valeur

    def get_gauche(self):
        # Retourne le sous-arbre gauche du nœud courant
        return self._gauche

    def get_droit(self):
        # Retourne le sous-arbre droit du nœud courant
        return self._droit

    # --- Setters : permettent de modifier les attributs privés 
    def set_valeur(self, valeur):
        # Modifie la valeur du nœud courant
        self._valeur = valeur

    def set_gauche(self, gauche):
        # Modifie le sous-arbre gauche du nœud courant
        self._gauche = gauche

    def set_droit(self, droit):
        # Modifie le sous-arbre droit du nœud courant
        self._droit = droit

    # --- Questions de vérification (Tests booléens)

    def est_vide(self):
        # Retourne True si le nœud est vide
        # Un nœud est vide si sa valeur ET ses deux sous-arbres sont None
        return self._valeur is None and self._gauche is None and self._droit is None

    def a_gauche(self):
        # Retourne True si le nœud a un sous-arbre gauche
        # c'est à dire si _gauche n'est pas None
        return self._gauche is not None

    def a_droit(self):
        # Retourne True si le nœud a un sous-arbre droit
        # c'est à dire si _droit n'est pas None
        return self._droit is not None

    def est_feuille(self):
        # Retourne True si le nœud est une feuille
        # Une feuille est un nœud qui n'est pas vide ET qui n'a pas d'enfants
        return not self.est_vide() and not self.a_gauche() and not self.a_droit()

    # --- Hauteur 

    def hauteur(self):
        # Retourne la hauteur de l'arbre (l'étage le plus profond)
        # = longueur du plus long chemin entre la racine et une feuille
        # Règle : arbre vide = -1 / feuille = 0
        if self.est_vide():
            return -1       # un arbre vide a une hauteur de -1
        if self.est_feuille():
            return 0        # une feuille a une hauteur de 0

        # On calcule la hauteur du sous-arbre gauche
        # Si il n'existe pas, on met -1
        h_gauche = self._gauche.hauteur() if self.a_gauche() else -1

        # On calcule la hauteur du sous-arbre droit
        # Si il n'existe pas, on met -1
        h_droit = self._droit.hauteur() if self.a_droit() else -1

        # La hauteur totale = 1 + le plus grand des deux sous-arbres
        return 1 + max(h_gauche, h_droit)

    # --- Ajout : arbre binaire de recherche

    def ajout(self, valeur):
        # Ajoute une valeur dans l'arbre binaire de recherche
        # Règle : valeur plus petite → on va à gauche
        #         valeur plus grande ou égale → on va à droite
        if self.est_vide():
            # Si le nœud est vide, on y met la valeur directement
            self._valeur = valeur
        elif valeur < self._valeur:
            # La valeur est plus petite, on va à gauche
            if self.a_gauche():
                # Il y a déjà un sous-arbre gauche, on continue récursivement
                self._gauche.ajout(valeur)
            else:
                # Pas de sous-arbre gauche, on crée une nouvelle feuille
                self._gauche = NoeudBinaire(valeur)
        else:
            # La valeur est plus grande ou égale, on va à droite
            if self.a_droit():
                # Il y a déjà un sous-arbre droit, on continue récursivement
                self._droit.ajout(valeur)
            else:
                # Pas de sous-arbre droit, on crée une nouvelle feuille
                self._droit = NoeudBinaire(valeur)

# --- Parcours (Différentes façons de visiter l'arbre)

    def parcours_prefixe(self):
        # Parcours préfixe : on visite dans l'ordre Racine → Gauche → Droite
        # Retourne une liste des valeurs dans cet ordre
        if self.est_vide():
            return []   # si le nœud est vide, on retourne une liste vide

        resultat = [self._valeur]   # on commence par la racine

        if self.a_gauche():
            # on ajoute récursivement les valeurs du sous-arbre gauche
            resultat += self._gauche.parcours_prefixe()

        if self.a_droit():
            # on ajoute récursivement les valeurs du sous-arbre droit
            resultat += self._droit.parcours_prefixe()

        return resultat
        # exemple sur A-B-C : résultat = [A, B, C]

    def parcours_suffixe(self):
        # Parcours suffixe : on visite dans l'ordre Gauche → Droite → Racine
        # Retourne une liste des valeurs dans cet ordre
        if self.est_vide():
            return []   # si le nœud est vide, on retourne une liste vide

        resultat = []   # on commence par une liste vide

        if self.a_gauche():
            # on ajoute récursivement les valeurs du sous-arbre gauche
            resultat += self._gauche.parcours_suffixe()

        if self.a_droit():
            # on ajoute récursivement les valeurs du sous-arbre droit
            resultat += self._droit.parcours_suffixe()

        resultat.append(self._valeur)   # on ajoute la racine EN DERNIER
        return resultat
        # exemple sur A-B-C : résultat = [B, C, A]

    def parcours_infixe(self):
        # Parcours infixe : on visite dans l'ordre Gauche → Racine → Droite
        # Retourne une liste des valeurs dans cet ordre
        if self.est_vide():
            return []   # si le nœud est vide, on retourne une liste vide

        resultat = []   # on commence par une liste vide

        if self.a_gauche():
            # on ajoute récursivement les valeurs du sous-arbre gauche
            resultat += self._gauche.parcours_infixe()

        resultat.append(self._valeur)   # on ajoute la racine AU MILIEU

        if self.a_droit():
            # on ajoute récursivement les valeurs du sous-arbre droit
            resultat += self._droit.parcours_infixe()

        return resultat
        # exemple sur A-B-C : résultat = [B, A, C]

    def parcours_largeur(self):
        # Parcours en largeur : on visite niveau par niveau de haut en bas
        # Retourne une liste des valeurs dans cet ordre
        if self.est_vide():
            return []   # si le nœud est vide, on retourne une liste vide

        file = [self]   # on met la racine dans une liste ( comme une file d'attente)
        resultat = []   # liste qui contiendra les valeurs dans l'ordre

        while file:
            # tant que la file n'est pas vide
            noeud = file.pop(0)                     # on prend le premier élément
            resultat.append(noeud.get_valeur())     # on ajoute sa valeur au résultat

            if noeud.a_gauche():
                file.append(noeud.get_gauche())     # on ajoute l'enfant gauche à la file

            if noeud.a_droit():
                file.append(noeud.get_droit())      # on ajoute l'enfant droit à la file

        return resultat
        # exemple sur A-B-C : résultat = [A, B, C]

    # --- Affichage ---

    def __str__(self):
        # Méthode appelée automatiquement par print()
        # Retourne une représentation textuelle de l'arbre
        if self.est_vide():
            return "(vide)"     # si l'arbre est vide on affiche (vide)
        return self._afficher("")   # sinon on appelle la méthode interne

    def _afficher(self, prefixe):
        # Méthode interne d'affichage récursif
        # prefixe = les caractères à afficher avant chaque nœud
        # Produit un affichage de la forme :
        #   A
        #   |--> B
        #        |--> C
        #        |--> D
        #   |--> E

        resultat = str(self._valeur) + "\n"     # on écrit la valeur du nœud actuel

        if not self.est_feuille():
            # si le nœud n'est pas une feuille, on affiche ses enfants
            if self.a_gauche():
                # on affiche l'enfant gauche avec une indentation
                resultat += prefixe + "|--> " + self._gauche._afficher(prefixe + "     ")
            else:
                # pas d'enfant gauche, on affiche une ligne vide
                resultat += prefixe + "|--> \n"

            if self.a_droit():
                # on affiche l'enfant droit avec une indentation
                resultat += prefixe + "|--> " + self._droit._afficher(prefixe + "     ")
            else:
                # pas d'enfant droit, on affiche une ligne vide
                resultat += prefixe + "|--> \n"

        return resultat


# --- Tests ---

if __name__ == "__main__":

    # Construction de l'arbre de l'exemple du cahier technique
    g = NoeudBinaire('G', None, None)   # feuille G
    f = NoeudBinaire('F', g, None)      # F avec G à gauche
    e = NoeudBinaire('E', None, f)      # E avec F à droite
    d = NoeudBinaire('D', None, None)   # feuille D
    c = NoeudBinaire('C', None, None)   # feuille C
    b = NoeudBinaire('B', c, d)         # B avec C à gauche et D à droite
    a = NoeudBinaire('A', b, e)         # A avec B à gauche et E à droite

    print("Affichage de l'arbre")
    print(a)

    print("Hauteur")
    print("Hauteur :", a.hauteur())     # Attendu : 3

    print("\nParcours")
    print("Prefixe :", a.parcours_prefixe())    # Attendu : [A, B, C, D, E, F, G]
    print("Suffixe :", a.parcours_suffixe())    # Attendu : [C, D, B, G, F, E, A]
    print("Infixe  :", a.parcours_infixe())     # Attendu : [C, B, D, A, E, G, F]
    print("Largeur :", a.parcours_largeur())    # Attendu : [A, B, E, C, D, F, G]

    print("\nTests booléens")
    print("a est vide ?   ", a.est_vide())      # Attendu : False
    print("a est feuille ?", a.est_feuille())   # Attendu : False
    print("c est feuille ?", c.est_feuille())   # Attendu : True
    print("a a gauche ?   ", a.a_gauche())      # Attendu : True
    print("e a gauche ?   ", e.a_gauche())      # Attendu : False

    print("\nTest ajout")
    racine = NoeudBinaire(5)        # on crée un arbre avec 5 comme racine
    for v in [3, 7, 1, 4, 6, 8]:   # on ajoute les valeurs une par une
        racine.ajout(v)
    # Le parcours infixe d'un arbre de recherche doit être trié
    print("Parcours infixe :", racine.parcours_infixe())
    print(racine)