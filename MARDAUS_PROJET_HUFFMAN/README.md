SAÉ 2.02 — Compression de données avec le codage de Huffman
Contexte
Ce projet est réalisé dans le cadre de la SAÉ 2.02 — Exploration algorithmique d’un problème du BUT Informatique.

L’objectif est d’implémenter en Python, en programmation orientée objet, un algorithme de compression sans perte : le codage de Huffman.
Ce travail mobilise des notions fondamentales d’algorithmique, en particulier les arbres binaires et la récursivité.

---

Objectifs
- Implémenter une structure d’arbre binaire
- Construire un arbre de Huffman à partir d’une chaîne de caractères
- Générer un encodage binaire basé sur les fréquences
- Compresser et décompresser une chaîne
- Mesurer l’efficacité de la compression

---

Équipe
MARDAUS Sébastien — groupe A5
PARIMELALAGAN Rakul — groupe A5
HARMALKAR Sumith — groupe A5

---

Contraintes techniques
Langage : Python
Programmation orientée objet
Modules autorisés : sys, os
Aucun module externe utilisé

---

Organisation du projet
/projet
│
├── Arbre_Binaire.py
├── Huffman.py
├── main.py
└── README.md


---

Arbre binaire
Structure
La classe NoeudBinaire représente un arbre binaire sous forme récursive.

Chaque nœud contient :

une valeur
un sous-arbre gauche
un sous-arbre droit

Un arbre vide est représenté par un nœud dont tous les attributs sont None.

---

Fonctionnalités
Tests structurels :

  
est_vide()
est_feuille()
a_gauche()
a_droit()

Méthodes récursives :

  
calcul de la hauteur
parcours préfixe, infixe, suffixe et en largeur

Affichage textuel de l’arbre

Extension : insertion dans un arbre binaire de recherche

---

Codage de Huffman
Principe
Le codage de Huffman est un algorithme de compression sans perte.
Il attribue à chaque caractère un code binaire dont la longueur dépend de sa fréquence d’apparition dans la chaîne.

Les caractères les plus fréquents reçoivent les codes les plus courts.

---
Étapes
Calcul des occurrences des caractères
Construction de l’arbre de Huffman
Attribution des codes binaires (0 pour la branche gauche, 1 pour la branche droite)
Compression de la chaîne
Décompression

---

Implémentation
La classe NoeudHuffman hérite de NoeudBinaire.

Chaque nœud contient :

une chaîne correspondant aux caractères du sous-arbre
un poids correspondant au nombre total d’occurrences

---

Fonctionnalités
Construction de l’arbre de Huffman
Calcul des codes binaires
Compression d’une chaîne
Décompression
Gestion du cas où un seul caractère est présent

---

Mesure du gain de compression
Le gain est calculé avec la formule suivante :

gain = (1 - taille_compressée / taille_initiale) × 100


La taille initiale est calculée en considérant un encodage ASCII (8 bits par caractère).

---

Tests
Le fichier main.py permet de vérifier :

la construction et l’affichage des arbres
les différents parcours
la génération des codes de Huffman
la compression et la décompression
la conservation des données après décompression

Plusieurs cas sont testés, y compris des cas particuliers.

---

Exécution
Lancer le programme avec la commande :

python main.py


---

Choix d’implémentation
utilisation de la récursivité pour les traitements sur les arbres
représentation des nœuds de Huffman sous forme de tuples (chaine, poids)
tri manuel des nœuds sans recours à des modules externes


---

Utilisation
Pour exécuter le programme de compression sur un dossier de fichiers :

python3 main.py input/

Le programme va :
1. Charger tous les fichiers .txt du dossier
2. Compresser chaque fichier avec l'algorithme de Huffman
3. Afficher les résultats dans la console
4. Générer un fichier resultats_compression.csv avec les statistiques

---

Fichiers de sortie
resultats_compression.csv : tableau des taux de compression pour chaque fichier

Format du CSV :
Fichier,Taille initiale (bits),Taille compressee (bits),Gain (%)
exemple.txt,8000,4523,43.5

---

Conclusion
Ce projet met en œuvre des concepts fondamentaux de l’algorithmique et de la programmation orientée objet.
Il permet d’illustrer concrètement l’intérêt des structures de données pour optimiser le stockage et le traitement de l’information.


