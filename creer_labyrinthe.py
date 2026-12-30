# IMPORTS

import random

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np

# INITIALISATION

n = 30

if n % 2 == 0:
    n += 1

# CODE


def init_lab(n):
    lab = np.zeros((n, n))
    nb = 2

    for i in range(n):
        for j in range(n):
            if i == 0 or j == 0 or i == n - 1 or j == n - 1:
                lab[i][j] = 1
            if i % 2 == 0 or j % 2 == 0:
                lab[i][j] = 1
            else:
                lab[i][j] = nb
                nb += 1
    return lab


def lab_fini(lab):
    for i in range(1, n-1, 2):
        for j in range(1, n-1, 2):
            if lab[i][j] != lab[1][1]:
                return False
    return True


def generer_lab(lab):
    c1 = 0
    c2 = 0
    while not lab_fini(lab):
        x = random.randint(1, n-2)
        y = random.randint(1, n-2)
        if x % 2 == y % 2:
            y = (y + 1)
            if y > n-2:
                if x % 2 == 0:
                    y = 1
                else:
                    y = 2
        if x % 2 == 1 and y % 2 == 0:
            c1 = lab[x][y-1]
            c2 = lab[x][y+1]
        else:
            c1 = lab[x-1][y]
            c2 = lab[x+1][y]
        if c1 != c2:
            for i in range(1, n-1, 2):
                for j in range(1, n-1, 2):
                    if lab[i][j] == c1:
                        lab[i][j] = c2
            lab[x][y] = c2
    for i in range(1, n-1):
        for j in range(1, n-1):
            if lab[i][j] != 1:
                lab[i][j] = 2
    lab[1][0] = 2
    lab[n-2][n-1] = 2


# AFFICHAGE

if __name__ == "__main__":

    lab = init_lab(n)

    generer_lab(lab)

    plt.matshow(lab, cmap=mpl.colormaps["inferno"])
    plt.show()
