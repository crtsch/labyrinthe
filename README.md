# LABYRINTHE

Bouts de codes `Python` pour :

- Générer un labyrinthe (méthode naïve et optimisation *Union-Find*)
- ~~Résoudre un labyrinthe~~ **(TODO)**

## Génération de labyrinthe (algorithme de Kruskal)


### Initialisation

On modélise le labyrinthe `lab` par une matrice $n \times n$ dont la case $(i, \ j)$ vaut 1 si c'est un mur, et 2 sinon.

On l'initialise à un quadrillage : toutes les cases sont un mur sauf celles dont les deux coordonnées sont impaires (qui seront forcément des chemins dans le labyrinthe final). À celles-ci on associe un id égal à $\frac{i-1}{2} \times \frac{n-1}{2} + \frac{j-1}{2}$ :

![Id des cases](/src/id_cases.png)

On initialise également :

- Un tableau `murs_cassables` qui contient les coordonnées des murs intérieurs ainsi que l'orientation de la cellule à laquelle ils appartiennent (`hor` si c'est un mur entre deux cases sur la même ligne, `ver` si c'est sur la même colonne)

- Un tableau `parent` de taille $N = (\frac{n-1}{2})^2$ (le nombre de cases aux deux coordonnées impaires) égal initialement à l'identité, qui permet de remonter au représentant de la classe d'une case dans la structure Union-Find

- Un tableau `taille` de taille $N$ initialisé à $[1, \dots, 1]$ qui contient en case $i$ la taille de la classe de $i$ (pour l'union par rang)

### Création du labyrinthe

Une fois le labyrinthe initialisé, on va pouvoir casser des murs pour créer le labyrinthe à proprement parler.

Pour cela, on mélange le tableau `murs_cassables`, et tant qu'il n'est pas vide ou qu'on a plusieurs classes Union-Find (donc que toutes les cases chemin ne sont pas inter-accessibles), on dépile le tableau et on fusionne les classes des cellules à gauche et à droite ou en haut et en bas du mur (selon si c'est un mur `hor` ou `ver`)

On obtient alors ce résultat :

![Labyrinthe](/labyrinthe.gif)


## ToDo

**Génération de labyrinthe :**

- [x] Kruskal

- [ ] DFS randomisé

- [ ] Aldous-Broder

- [ ] Division récursive

- [ ] Prim

- [ ] Wilson

**Résolution de labyrinthe :**

- [ ] BFS

- [ ] Glouton

- [ ] Dijkstra

- [ ] A*

- [ ] BFS bidirectionnel


## Utilisation de l'IA et de sources extérieures sur ce projet

**Tout le code du repo (dont ce README) a été imaginé et écrit par un humain.**

Les modèles gratuits de *Google Gemini* ont été utilisés un nombre très limité de fois pour aider au debug ou indiquer les erreurs de raisonnement (notamment pour la structure Union-Find, dont quelques subtilités du cours de prépa ont pu être oubliées entre temps 🙈), sans jamais copier/coller bêtement du code généré par l'IA.

J'ai également consulté des threads *StackOverflow* pour faciliter la manipulation de MatPlotLib / PyPlot (`cmap` et génération des GIFS)

Merci à Dimension Code pour sa [vidéo](https://www.youtube.com/watch?v=K7vaT8bZRuk) (et le [code associé](https://github.com/angeluriot/Maze_solver)), qui m'a donné l'idée de tout recoder par moi-même