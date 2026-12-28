from binarytree import Node 
from collections import deque 

def huffman(dict_freq):
    """
    construit l'arbre de Huffman à partir d'un dictionnaire de fréquences.
    
    argument:
        dict_freq: dictionnaire {caractère: fréquence}
    
    return:
        la racine de l'arbre de Huffman
    """
    file = deque()  #file pour stocker les nœuds avec leurs fréquences

    if not dict_freq:
        return None

    #creation des feuilles initiales (un noeud par caractère)
    for c in dict_freq:
        feuille = Node(c)  #crée un noeud avec le caractere comme valeur
        file.append((feuille, dict_freq[c]))  #ajoute (noeud, fréquence) à la file
    
    #on trie la file par fréquence croissante
    file = deque(sorted(file, key=lambda x: x[1]))
    
    #construction de l'arbre: fusionne les deux noeuds de plus basse frequence
    while len(file) > 1:
        noeud_parent = Node("")  #crée un noeud interne sans valeur
        
        #recupere les deux noeuds avec les frequences les plus basses
        noeudgauche = file.popleft()
        noeuddroit = file.popleft()
        
        #attache les noeuds enfants au noeud parent
        noeud_parent.left = noeudgauche[0]
        noeud_parent.right = noeuddroit[0]
        
        #calcule la frequence combinée
        freq_combined = noeudgauche[1] + noeuddroit[1]
        
        # ajoute le nouveau noeud a la file
        file.append((noeud_parent, freq_combined))
        
        #on retrie la file pour maintenir l'ordre croissant
        file = deque(sorted(file, key=lambda x: x[1]))

    #reetourne la racine de l'arbre (le seul element restant dans la file)
    return file[0][0]


def frequence(texte):
    """
    calcule la frequence d'apparition de chaque caractere dans un texte.
    
    argument:
        texte: chaine de caracteres a analyser
    
    return:
        dictionnaire {caractere: frequence}
    """
    frequence = {}
    for char in texte:
        if char in frequence:
            frequence[char] += 1
        else:
            frequence[char] = 1
    print(frequence)  #affiche le dictionnaire de fréquence (c'est juste un debug)
    return frequence


def calculercode(noeud, code, dictionnaire):
    """
    parcourt l'arbre de huffman pour generer les codes binaires de chaque caractere
    
    Args:
        noeud: noeud actuel dans l'arbre
        code: code binaire accumulé jusqu'à ce nœud
        dictionnaire: dictionnaire pour stocker les résultats
    
    return:
        dictionnaire {caractere: code_binaire}
    """
    if noeud is None:
        return dictionnaire
    
    #si c'est une feuille (contient un caractère)
    if noeud.left is None and noeud.right is None:
        dictionnaire[noeud.value] = code if code != "" else "0"
        return dictionnaire
    
    #parcours récursif de l'arbre:


    #a gauche : ajoute '0' au code
    if noeud.left:
        calculercode(noeud.left, code + "0", dictionnaire)
    
    #a droite: ajoute '1' au code
    if noeud.right:
        calculercode(noeud.right, code + "1", dictionnaire)
    
    return dictionnaire


def bin_to_text(code_bin, arbre):
    """
    decode un code binaire en texte en utilisant l'arbre de huffman
    
    arguments:
        code_bin: chaine binaire (suite de 0 et 1)
        arbre:racine de l'arbre de Huffman
    
    return:
        texte décodé
    """
    texte = ""
    noeud_courant = arbre  # commence a la racine de l'arbre

    if arbre is None:
        return ""
    if arbre.left is None and arbre.right is None:
        return arbre.value * len(code_bin)
    
    for bit in code_bin:
        if bit == "0":
            noeud_courant = noeud_courant.left  # va a gauche pour '0'
        else: 
            noeud_courant = noeud_courant.right  #va a droite pour '1'
        
        #si on atteint une feuille, on a trouvé un caractere
        if noeud_courant.left is None and noeud_courant.right is None:
            texte += noeud_courant.value  #ajoute le caractere au texte
            noeud_courant = arbre  #retourne a la racine pour decoder le prochain caractere
    
    return texte


def text_to_bin(texte, codes):
    """
    encode un texte en binaire en utilisant le dictionnaire de codes huffman.
    
    arguments:
        texte: le texte a encoder
        codes: dictionnaire {caractere: code_binaire}
    
    return:
        chaine binaire encodée
    """
    binaire = ""
    for char in texte:
        binaire += codes[char]  #remplace chaque caractere par son code huffman
    return binaire


#------------------------------------------------------------------#

#etape1: calcul des frequences
freq = frequence("exemple de blabla à compresser")

#etape 2:construction de l'arbre de Huffman
arbre = huffman(freq)

#etape3: generation des codes binaire
code = calculercode(arbre, "", {})

print("Fréquences:", freq)
print("Codes:", code)

#test d'encodage et decodage
texte_test = "exemple de blabla à compresser"
binaire = text_to_bin(texte_test, code)  #encode le texte
texte_decode = bin_to_text(binaire, arbre)  #decode le binaire

print(f"original: {texte_test}")
print(f"compressé: {binaire}")
print(f"décompressé: {texte_decode}")

#calcul taux de compression
nb_bits_ascii_etendu = len(texte_test) * 8  #taille en ascii étendu (8 bits par caractere)
print(nb_bits_ascii_etendu)  #affiche la taille en ascii

nb_bits_huffman = len(binaire)  #taille apres compression Huffman
print(nb_bits_huffman)  #affiche la taille avec Huffman

#calcul du pourcentage de compression
print(f"taux de compression: {(1 - nb_bits_huffman/nb_bits_ascii_etendu)*100:.2f} %")

#sous licence GPLv3

