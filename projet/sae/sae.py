from classes.pilefile import *
import tkinter as tk
import random
class Labyrinthe:
    """Modélise un labyrinthe sous forme de grille 2D et permet sa résolution."""
    def __init__(self, modele):
        self.modele = modele
        self.lignes = len(modele)
        self.colonnes = len(modele[0])
        self.entree = self.trouver_entree()
        self.sortie = self.trouver_sortie()
        for ligne in modele:
            if len(ligne) != self.colonnes:
                raise ValueError("La grille doit être rectangulaire")
        if self.entree is None or self.sortie is None:
            raise ValueError("Le labyrinthe doit contenir une entrée 'S' et une sortie 'E'")

    def afficher_labyrinthe(self):
        """
        Affiche la grille du labyrinthe dans le terminal.
        """
        chaine=""
        for i in range(self.lignes):
            chaine+='\n'
            for j in range(self.colonnes):
                if self.modele[i][j]=='#':
                    chaine+=' # ' 
                if self.modele[i][j]=='S':
                    chaine+=' S '
                if self.modele[i][j]=='E':
                    chaine+=' E '
                if self.modele[i][j]=='.':
                    chaine+=' . '
        print(chaine)

    def est_valide(self, ligne, colonne):
        """
        Vérifie si la case (ligne, colonne) est dans la grille et n'est pas un mur ('#').
        """
        if 0 <= ligne < self.lignes and 0 <= colonne < self.colonnes and self.modele[ligne][colonne] != '#':
            return True
        return False

    def trouver_entree(self):
        """
        Recherche et renvoie les coordonnées (ligne, colonne) de l'entrée 'S'.
        """
        for i in range(self.lignes):
            for j in range(self.colonnes):
                if self.modele[i][j] == 'S':
                    return (i,j)
        return

    def trouver_sortie(self):
        """
        Recherche et renvoie les coordonnées (ligne, colonne) de la sortie 'E'.
        """
        for i in range(self.lignes):
            for j in range(self.colonnes):
                if self.modele[i][j] == 'E':
                    return (i,j)
        return
    
    def res_dfs(self):
        """
        Résout le labyrinthe en profondeur (DFS) et renvoie (trouvé, chemin, nb_visites).
        """
        p=Pile()
        p.empiler(self.entree)
        visit=[self.entree]
        pred = {self.entree : None}
        while not p.est_vide() :
            sommet = p.depiler()
            if sommet == self.sortie:
                break
            ligne, colonne = sommet
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for dl, dc in directions:
                v_ligne = ligne + dl
                v_colonne = colonne + dc
                voisin = (v_ligne, v_colonne)
                if self.est_valide(v_ligne, v_colonne) and voisin not in visit:
                    visit.append(voisin)
                    pred[voisin] = sommet
                    p.empiler(voisin)
        if self.sortie not in pred:
            return False, [], len(visit), visit
        chemin = []
        courant = self.sortie
        while courant is not None:
            chemin.append(courant)
            courant = pred[courant]
        chemin.reverse()
        return True, chemin, len(visit), visit
    
    def res_bfs(self):
        """
        Résout le labyrinthe en largeur BFS et renvoie (trouvé, chemin, nb_visites).
        """
        f=File()
        f.ajouter(self.entree)
        visit=[self.entree]
        pred = {self.entree : None}
        while not f.est_vide() :
            sommet = f.enlever()
            if sommet == self.sortie:
                break
            ligne, colonne = sommet
            directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
            for dl, dc in directions:
                v_ligne = ligne + dl
                v_colonne = colonne + dc
                voisin = (v_ligne, v_colonne)
                if self.est_valide(v_ligne, v_colonne) and voisin not in visit:
                    visit.append(voisin)
                    pred[voisin] = sommet
                    f.ajouter(voisin)
        if self.sortie not in pred:
            return False, [], len(visit), visit
        chemin = []
        courant = self.sortie
        while courant is not None:
            chemin.append(courant)
            courant = pred[courant]
        chemin.reverse()
        return True, chemin, len(visit), visit
    
    def afficher_chemin(self, chemin, symbole='*'):
        """Affiche une copie du labyrinthe avec le chemin tracé."""
        grille_copie = [ligne[:] for ligne in self.modele]
        for ligne, colonne in chemin:
            if grille_copie[ligne][colonne] != 'S' and grille_copie[ligne][colonne] != 'E':
                grille_copie[ligne][colonne] = symbole        
        for ligne in grille_copie:
            print(" ".join(ligne))
            
    def generer_labyrinthe(self, ligne = 15, colonne = 15):
        """
        génère un labyrinthe de taille donnée, de base 15*15
        """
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
        cases_libres = [(i, j) for i in range(ligne) for j in range(colonne) if nv_lab[i][j] == '.']
        entree, sortie = random.sample(cases_libres, 2)
        while abs(entree[0] - sortie[0]) + abs(entree[1] - sortie[1]) < (ligne + colonne) // 2:
            entree, sortie = random.sample(cases_libres, 2)
        nv_lab[entree[0]][entree[1]] = 'S'
        nv_lab[sortie[0]][sortie[1]] = 'E'
        return Labyrinthe(nv_lab)
        
        
class Interface:
    """ 
    Fournit l'interface Tkinter, une fenêtre s'ouvre avec le lab etc.
    """
    def __init__(self, fenetre, labyrinthes):
        self.fenetre = fenetre
        self.fenetre.title("SAE Labyrinthe")
        self.labyrinthe = labyrinthes
        self.index_lab = 0
        
        cadre_boutons = tk.Frame(self.fenetre)
        cadre_boutons.pack(pady=10)
        
        """Mise en place des boutons de base, rattachés aux fonctions prévues pour."""
        tk.Button(cadre_boutons, text="Nouveau labyrinthe", command=self.nouveau_labyrinthe).pack(side=tk.LEFT, padx=5)
        tk.Button(cadre_boutons, text="Résoudre DFS", command=self.resoudre_dfs).pack(side=tk.LEFT, padx=5)
        tk.Button(cadre_boutons, text="Résoudre BFS", command=self.resoudre_bfs).pack(side=tk.LEFT, padx=5)
        tk.Button(cadre_boutons, text="Effacer", command=self.effacer).pack(side=tk.LEFT, padx=5)
        tk.Button(cadre_boutons, text="Labyrinthe suivant", command=self.labyrinthe_suivant).pack(side=tk.LEFT, padx=5) 
        self.label_info = tk.Label(self.fenetre, text="Prêt.")
        self.label_info.pack(pady=5)

        self.canvas = tk.Canvas(self.fenetre, width=350, height=350, bg="white")
        self.canvas.pack(padx=10, pady=10)
        
        #L'utilisateur, pour le nouveau lab, entre le nombre de lignes et colonnes qu'il souhaite
        tk.Label(cadre_boutons, text="Lignes :").pack(side=tk.LEFT, padx=2)
        self.entry_lignes = tk.Entry(cadre_boutons, width=4)
        self.entry_lignes.insert(0, "15")  # Valeur par défaut
        self.entry_lignes.pack(side=tk.LEFT, padx=2)
        tk.Label(cadre_boutons, text="Colonnes :").pack(side=tk.LEFT, padx=2)
        self.entry_colonnes = tk.Entry(cadre_boutons, width=4)
        self.entry_colonnes.insert(0, "15")  # Valeur par défaut
        self.entry_colonnes.pack(side=tk.LEFT, padx=5)
        
        self.taille_case = 30
        self.lab = self.labyrinthe[self.index_lab]
        self.dessiner_grille()
        
    def dessiner_grille(self, visites=None, chemin=None):
        """Dessine la grille avec un code couleur cohérent, bleu foncé murs, Vert la sortie, rouge l'entrée, jaune si le 
        chemin est troué, bleu clair les cases explorées sinon blanches"""
        self.canvas.delete("all")
        self.taille_case = min(30, 600 // max(self.lab.lignes, self.lab.colonnes))
        largeur = self.lab.colonnes * self.taille_case
        hauteur = self.lab.lignes * self.taille_case
        self.canvas.config(width=largeur, height=hauteur)

        for i in range(self.lab.lignes):
            for j in range(self.lab.colonnes):
                case = self.lab.modele[i][j]
                if case == '#':
                    couleur = "#1C232A"
                elif case == 'S':
                    couleur = "#00FF0D"
                elif case == 'E':
                    couleur = "#FF0000"
                elif chemin is not None and (i, j) in chemin:
                    couleur = "yellow" #chemin
                elif visites is not None and (i, j) in visites:
                    couleur = "#76B2EF" #exploré
                else:
                    couleur = "white"

                x1 = j * self.taille_case
                y1 = i * self.taille_case
                x2 = x1 + self.taille_case
                y2 = y1 + self.taille_case

                self.canvas.create_rectangle(x1, y1, x2, y2, fill=couleur, outline="gray") 
        
    def effacer(self):
        """Efface les cases explorer et le chemin s'il y en a un"""
        self.dessiner_grille()
        self.label_info.config(text="Affichage effacé.")
        
    def resoudre_bfs(self):
        """permet de résoudre le chemin en utilisant le parcours en largeur"""
        trouve, chemin, nb_visites, visites = self.lab.res_bfs()
        if trouve:
            self.dessiner_grille(visites=visites, chemin=chemin)
            self.label_info.config(text=f"BFS : Solution trouvée ! Chemin : {len(chemin)} cases | Explorées : {nb_visites}")
        else:
            self.dessiner_grille(visites=visites)
            self.label_info.config(text=f"BFS : Aucune solution. Cases explorées : {nb_visites}")
            
    def resoudre_dfs(self):
        """permet de résoudre le chemin en utilisant le parcours en profondeur"""
        trouve, chemin, nb_visites, visites = self.lab.res_dfs()
        if trouve:
            self.dessiner_grille(visites=visites, chemin=chemin)
            self.label_info.config(text=f"DFS : Solution trouvée ! Chemin : {len(chemin)} cases | Explorées : {nb_visites}")
        else:
            self.dessiner_grille(visites=visites)
            self.label_info.config(text=f"DFS : Aucune solution... Cases explorées : {nb_visites}")
            
    def nouveau_labyrinthe(self):
        """Génère un nouvau labyrinthe aléatoire avec les mesures données par l'utilisateur"""
        try:
            l = int(self.entry_lignes.get())
            c = int(self.entry_colonnes.get())
        except ValueError:
            self.label_info.config(text="Erreur : entrez des nombres entiers.")
            return

        if l < 5 or c < 5:
            self.label_info.config(text="Erreur : dimensions minimales 5x5.")
            return

        # Ajustement automatique si pair (ex: 10 -> 11)
        if l % 2 == 0:
            l += 1
        if c % 2 == 0:
            c += 1

        self.lab = self.lab.generer_labyrinthe(l, c)
        self.dessiner_grille()
        self.label_info.config(text=f"Labyrinthe généré ({l}x{c}).")
        
    def labyrinthe_suivant(self):
        """Passe au labyrinthe de test suivant dans la liste."""
        self.index_lab = (self.index_lab + 1) % len(self.labyrinthe)
        self.lab = self.labyrinthe[self.index_lab]
        self.dessiner_grille()
        self.label_info.config(text=f"Labyrinthe test {self.index_lab + 1}/{len(self.labyrinthe)}")

if __name__ == "__main__":
    """Lance la fenêtre"""
    racine = tk.Tk()
    app = Interface(racine, [l1, l2, l3, l4])
    racine.mainloop()