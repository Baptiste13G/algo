Pour lancer l'application : 
Placez-vous dans le répertoire, ici "projet", à l'aide des commandes cd (dans un terminal).
Ensuite dans ce terminal, tapez "python3 main.py"
L'application devrait se lancer. 
Il y a plusieurs boutons : 
-Nouveau labyrinthe qui génère aléatoirement un nouveau labyrinthe.
-Résoudre DFS, qui résout le labyrinthe grâce à la méthode DFS (en profondeur), à l'aide d'une Pile. (LIFO)
-Résoudre BFS, qui résout le labyrinthe grâce à la méthode BFS (en largeur), à l'aide d'une File. (FIFO)
-Effacer, qui efface le chemin (s'il y en a un) et les cases visitées.
-Labyrinthe suivant qui affiche le labyrinthe suivant, de base il y en a 5.
-Il y a ensuite les zones lignes et colonnes, ou l'on peut rentrer le nombre que l'on souhaite,
(plus les nombres sont grand plus le temps à le créer et le résoudre augmente) pour créer un nouveau 
labyrinthe grâce au premier bouton "Nouveau labyrinthe"

Code couleur :
-Noir ce sont les murs du labyrinthe
-Rouge est la sortie du labyrinthe
-Vert est l'entrée du labyrinthe
-Jaune cases constituant le chemin trouvé entre l'entrée et la sortie du labyrinthe
-Bleu clair cases explorées par l'algorithme mais ne faisant pas partie du chemin

Une ligne s'affiche également montrant la méthode utilisé, si une solution a été trouvé, le nombre de cases du chemin trouvé, le temps pour résoudre le labyrinthe et le nombres de cases explorés 

