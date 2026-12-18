# Compression de Huffman

Projet de BUT Informatique (SAÉ 2.02, *Exploration algorithmique d'un problème*).
Le codage de Huffman est implémenté en Python orienté objet, sans aucun module externe.
C'est un algorithme de compression sans perte : les caractères fréquents reçoivent des codes courts.

## Résultats

| Fichier | Taille initiale (bits) | Compressée (bits) | Gain |
|---|---|---|---|
| À la recherche du temps perdu | 58 544 112 | 31 206 042 | 46,7 % |
| Les Misérables | 5 243 808 | 2 889 031 | 44,9 % |
| Le Savetier et le Financier | 16 312 | 9 187 | 43,7 % |
| Le Cid (extrait) | 1 024 | 557 | 45,6 % |
| marcheTrain | 360 | 164 | 54,4 % |

Sur les textes longs, le gain est d'environ 45 %.

## Fonctionnement

1. **Effectifs** : on compte le nombre d'apparitions de chaque caractère.
2. **Arbre** : on fusionne les deux nœuds les plus légers jusqu'à n'en garder qu'un.
3. **Codes** : on parcourt l'arbre récursivement, 0 à gauche et 1 à droite.
4. **Compression** : chaque caractère est remplacé par son code.
5. **Décompression** : on relit les bits en descendant dans l'arbre, puis on vérifie que le texte est identique.

## Organisation

```
MARDAUS_PROJET_HUFFMAN/
├── Arbre_Binaire.py          # classe NoeudBinaire : parcours, hauteur, ajout (ABR)
├── Huffman.py                # classe NoeudHuffman : construction, codes, (dé)compression
├── data.py                   # lecture des fichiers, conversion ASCII, rapports
├── main.py                   # démonstration complète en 3 parties
├── input/input/*.txt         # textes de test
├── resultats_compression.csv # résultats
├── rapport_compression.txt   # rapport lisible
└── README.md                 # rapport détaillé du projet
```

## Lancer

Python 3, aucune dépendance.

```bash
cd MARDAUS_PROJET_HUFFMAN
python main.py
```

Le rapport détaillé est dans [`MARDAUS_PROJET_HUFFMAN/README.md`](MARDAUS_PROJET_HUFFMAN/README.md).

## Équipe

Sébastien Mardaus, Rakul Parimelalagan, Sumith Harmalkar. BUT Informatique, IUT de Créteil-Vitry, groupe A5.
