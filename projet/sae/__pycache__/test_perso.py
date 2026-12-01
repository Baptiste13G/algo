def generer_labyrinthe(ligne = 15, colonne = 15):
    nv_lab = [['#' for _ in range(colonne)] for _ in range(ligne)]
    
    depart = (1, 1)
    nv_lab[1][1] = '.'
    visites = [depart]
    p = Pile()
    p.empiler(depart)

    directions = [(-2, 0), (2, 0), (0, -2), (0, 2)]

    # 3. Exploration avec retour arrière via la Pile
    while not p.est_vide():
        l, c = p.sommet()  # On regarde le sommet sans dépiler tout de suite
        voisins = []
        for dl, dc in directions:
            nl, nc = l + dl, c + dc
            if 1 <= nl < ligne - 1 and 1 <= nc < colonne - 1 and (nl, nc) not in visites:
                voisins.append((nl, nc, dl // 2, dc // 2))

        if voisins:
            # Choisir aléatoirement un voisin non visité et ouvrir le mur intermédiaire
            nl, nc, mur_dl, mur_dc = random.choice(voisins)
            nv_lab[l + mur_dl][c + mur_dc] = '.'
            nv_lab[nl][nc] = '.'
            visites.append((nl, nc))
            p.empiler((nl, nc))
        else:
            # Aucun voisin disponible : retour en arrière
            p.depiler()

    # 4. Placer l'entrée et la sortie
    nv_lab[1][1] = 'S'
    nv_lab[ligne - 2][colonne - 2] = 'E'

    return Labyrinthe(nv_lab)
        
lab=generer_labyrinthe()
print(lab)