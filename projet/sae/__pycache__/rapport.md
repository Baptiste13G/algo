Rapport :

Partie 3.2 Questions : 

Pourquoi faut-il mémoriser les positions visitées? 
Pour éviter les cycles infinis et garantir la terminaison et le retour arrière. 
Cycles infinis => un voisin d'une case est toujours la case d'ou on vient. sans la mémoriser on ne ferait que des allers-retours entre les deux.
Garantir la terminaison et le retour arrière => si tous es voisins d'une case sont explorés, on dépile pour revenir en arrière jusqu'à ce que la pile soit vide.

Quel est le rôle de la pile?
Le rôle de la pile est donc d'avancer en profondeur dans le chemin, et de gerer le retour en arrière.

Le DFS garantit-il de trouver un chemin le plus court? Justifiez.
Non, parce que ce parcours explore le premier chemin jusqu'au bout et cela jusqu'à trouver un chemin qui mène à la sortie.

Quelle est la complexité temporelle du DFS sur une grille de n ×m cases? Donnez également
une borne pour la mémoire supplémentaire.
Compléxité de O(n x m), si la sortie se trouve à la dernière case vérifié ou s'il n'y a pas de sortie, ce parcours va explorer toutes les cases, donc le nombre d'opération est proportionnel au nombre de case
Mémoire supplémentaire O(n x m) car le parcours utilise 3 autres structures, une liste d'au plus n x m éléments (visit), un dictionnaire des predecesseurs au + n x m entrées et enfin une Pile qui pareil peut aller jusqu'à n x m cases. 

Partie 4.2 

Quelle différence fondamentale existe entre la pile du DFS et la file du BFS ?
Pile LIFO (Last In First Out) File FIFO (First In First Out). 
Pile => on traite d'abord le voisin le plus récent.
File => on traite chaque case dans son ordre d'arrivé, donc les voisins proches avant les éloignés.

Pourquoi le BFS trouve-t-il un chemin le plus court lorsque tous les déplacements ont le même coût ?
Grâce à la structure de la File qui permet d'explorer par vague le labyrinthe, vague d'une distance croissante : Les cases accessible en 1 déplacement, puis 2, etc..

Pourquoi mémoriser le prédécesseur de chaque position ?
Pour obtenir l'itinéraire de l'entrée jusqu'à la sortie, sans cette liste de predecesseurs on pourrait juste savoir si il existe une sortie, pas le chemin.

Quelle est la complexité temporelle et spatiale du BFS
Temporelle : O(n x m) 
Spatiale : O(n x m)

Dans quels cas le DFS peut-il explorer moins de cases que le BFS ? Pourquoi cela ne signifie-t-il pas qu’il est toujours préférable ?
Dans le cas ou le premier chemin choisi est le bon, aussi lorsque l'entrée et la sortie sont éloigné.
Pas toujours préférable car le DFS ne renvoie pas le chemin optimal, car il ne renvoie que le premier chemin trouvé.

