# Projet NSI Compression de Huffman

Script Python qui implémente l'algorithme de codage de Huffman pour compresser et décompresser du texte. Le programme calcule les fréquences, construit l'arbre binaire, génère les codes, encode/décode le texte et affiche le taux de compression par rapport à l'ASCII étendu (8 bits par caractère).

## Auteur
Dition Tairi

### Contenu

- "huffman.py" : le script complet avec les fonctions "frequence", "huffman", "calculercode", "text_to_bin" et "bin_to_text". Les cas limites (texte vide et caractère unique répété) sont gérés.

#### Lancer le projet

Il faut installer la bibliothèque "binarytree" puis lancer le script:

```bash
pip install binarytree
python huffman.py