# %%

# IMPORTS

import random

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import animation

# INITIALISATION

n = 30

if n % 2 == 0:
    n += 1


# CODE

def melange(lst):
    for i in range(len(lst) - 1, 0, -1):
        j = random.randint(0, i)
        lst[i], lst[j] = lst[j], lst[i]


def id_case(i, j, n):
    return ((i-1) // 2) * ((n-1) // 2) + ((j-1) // 2)


def find(a, parent):
    racine = a
    while parent[racine] != racine:
        racine = parent[racine]
    courant = a
    while parent[courant] != racine:
        suivant = parent[courant]
        parent[courant] = racine
        courant = suivant
    return racine


def union(a, b, parent, taille):
    parent_a = find(a, parent)
    parent_b = find(b, parent)
    
    if parent_a == parent_b:
        return False
    
    grand = parent_a
    petit = parent_b

    if taille[parent_a] < taille[parent_b]:
        grand = parent_b
        petit = parent_a

    parent[petit] = grand
    taille[grand] = taille[grand] + taille[petit]
    
    return True


def init_lab(n):
    lab = np.zeros((n, n))
    nb = 0
    N = ((n-1) // 2) ** 2
    murs_cassables = []
    parent = [i for i in range(N)]
    taille = [1] * N

    for i in range(n):
        for j in range(n):
            if i % 2 == 0 or j % 2 == 0:
                lab[i][j] = 1
            else:
                lab[i][j] = 2
                nb += 1
            if i > 0 and j > 0 and i < n-1 and j < n-1 and i % 2 != j % 2:
                if i % 2 == 0:
                    murs_cassables.append((i, j, 'ver'))
                else:
                    murs_cassables.append((i, j, 'hor'))
    return lab, murs_cassables, nb, parent, taille


def generer_lab(n, lab, murs_cassables, nb_composantes, parent, taille):
    c1 = 0
    c2 = 0

    melange(murs_cassables)
    
    while nb_composantes > 1 and len(murs_cassables) > 0:

        x, y, dir = murs_cassables.pop()
        
        if dir == 'hor':
            c1 = id_case(x, y-1, n)
            c2 = id_case(x, y+1, n)
        else:
            c1 = id_case(x-1, y, n)
            c2 = id_case(x+1, y, n)

        if union(c1, c2, parent, taille):
            lab[x][y] = 2
            nb_composantes -= 1

    lab[1][0] = 2
    lab[n-2][n-1] = 2


# ANIMATION

def generer_lab_gif(n, lab, murs_cassables, nb_composantes, parent, taille):
    etapes = [lab.copy()]
    melange(murs_cassables)

    while nb_composantes > 1 and len(murs_cassables) > 0:
        x, y, dir = murs_cassables.pop()

        if dir == 'hor':
            c1 = id_case(x, y - 1, n)
            c2 = id_case(x, y + 1, n)
        else:
            c1 = id_case(x - 1, y, n)
            c2 = id_case(x + 1, y, n)

        if union(c1, c2, parent, taille):
            lab[x][y] = 2
            nb_composantes -= 1
            etapes.append(lab.copy())

    lab[1][0] = 2
    lab[n - 2][n - 1] = 2
    etapes.append(lab.copy())

    return etapes


def exporter_gif(etapes, nom_fichier="labyrinthe.gif", fps=20):
    fig, ax = plt.subplots()
    ax.axis("off")

    etapes.extend([lab.copy()] * 39)

    im = ax.matshow(etapes[0], cmap=mpl.colormaps["inferno"], vmin=1, vmax=2)

    def update(frame):
        im.set_data(etapes[frame])
        return [im]

    ani = animation.FuncAnimation(
        fig,
        update,
        frames=len(etapes),
        interval=1000 / fps,
        blit=True,
    )

    ani.save(nom_fichier, writer="pillow", fps=fps)
    plt.close(fig)


# AFFICHAGE

if __name__ == "__main__":

    lab, murs_cassables, nb_composantes, parent, taille = init_lab(n)

    etapes = generer_lab_gif(n, lab, murs_cassables, nb_composantes, parent, taille)

    exporter_gif(etapes, "labyrinthe.gif", fps=30)

    plt.matshow(lab, cmap=mpl.colormaps["inferno"])
    plt.show()
