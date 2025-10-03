"""Programme qui permet de lire un fichier CSV et d'en extraire des informations."""

#### Imports et définition des variables globales

FILENAME = "listes.csv"

#### Fonctions secondaires

def read_data(filename):
    """retourne le contenu du fichier <filename>

    Args:
        filename (str): nom du fichier à lire

    Returns:
        list: le contenu du fichier (1 list par ligne)
    """
    l_1 = []
    l_2 = []
    l = []
    with open(filename, mode = 'r', encoding = 'utf8') as f:
        l_1 = f.readlines()
    for elt_1 in l_1:
        sous_liste_1 = elt_1.split(';')
        l_2.append(sous_liste_1)
    for sous_liste_2 in l_2:
        sous_liste_final = []
        for elt_2 in sous_liste_2:
            sous_liste_final.append(int(elt_2))
        l.append(sous_liste_final)
    return l

def get_list_k(data, k):
    """Retourne la k-ième liste du tableau data"""
    l = 0
    for i, elt in enumerate(data):
        if i == k:
            l = elt
    return l

def get_first(l):
    """Retourne le premier élément de la liste l"""
    return l[0]

def get_last(l):
    """Retourne le dernier élément de la liste l"""
    return l[-1]

def get_max(l):
    """Retourne le plus grand élément de la liste l"""
    return max(l)

def get_min(l):
    """Rtourne le plus petit élément de la liste l"""
    return min(l)

def get_sum(l):
    """Retourne la somme des éléments de la liste l"""
    return sum(l)


#### Fonction principale


def main():
    """Permet de tester les fonctions précédentes"""
    data = read_data(FILENAME)
    for i, l in enumerate(data):
        print(i, l)
    k = 37
    a = get_list_k(data, k)
    print(k, get_list_k(data, 37))
    print(get_first(a))
    print(get_last(a))
    print(get_max(a))
    print(get_min(a))
    print(get_sum(a))


if __name__ == "__main__":
    main()
