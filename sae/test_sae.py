import time
from sae.sae import Labyrinthe  # Adapte en "from sae.sae import Labyrinthe" si besoin

def verifier_validite_chemin(lab, chemin):
    """Vérifie qu'un chemin commence en S, finit en E et ne traverse aucun mur."""
    assert len(chemin) > 0, "Le chemin ne doit pas être vide"
    assert chemin[0] == lab.entree, "Le chemin doit commencer à l'entrée S"
    assert chemin[-1] == lab.sortie, "Le chemin doit finir à la sortie E"
    for i in range(len(chemin)):
        l, c = chemin[i]
        assert lab.est_valide(l, c), f"Case invalide dans le chemin : {(l, c)}"
        if i > 0:
            pl, pc = chemin[i - 1]
            # Vérifie que deux cases consécutives sont bien adjacentes (distance de Manhattan = 1)
            assert abs(l - pl) + abs(c - pc) == 1, f"Saut interdit entre {(pl, pc)} et {(l, c)}"

def lancer_tests():
    print("--- LANCEMENT DES TESTS UNITAIRES ---")

    # 1. Tests de validation de grille (__init__)
    cas_invalides = [
        ([['.', '.', 'E']], "sans entrée S"),
        ([['S', '.', '.']], "sans sortie E"),
        ([['S', '.'], ['E']], "non rectangulaire")
    ]
    for grille, description in cas_invalides:
        try:
            Labyrinthe(grille)
            assert False, f"Erreur non levée pour un labyrinthe {description}"
        except ValueError:
            pass
    print("[OK] Validation des grilles invalides (ValueError)")

    # 2. Tests des méthodes de base (est_valide, trouver_entree, trouver_sortie)
    lab1 = Labyrinthe([
        ['S', '.', '#'],
        ['#', '.', '.'],
        ['#', '#', 'E']
    ])
    assert lab1.trouver_entree() == (0, 0)
    assert lab1.trouver_sortie() == (2, 2)
    assert lab1.est_valide(0, 1) is True
    assert lab1.est_valide(0, 2) is False   # Mur '#'
    assert lab1.est_valide(-1, 0) is False  # Hors grille
    assert lab1.est_valide(3, 0) is False   # Hors grille
    print("[OK] Méthodes de base (entree, sortie, est_valide)")

    # 3. Tests de résolution DFS et BFS sur labyrinthe avec boucles
    lab_boucle = Labyrinthe([
        ['S', '.', '.', '.', '.', '.', '.'],
        ['.', '#', '#', '#', '#', '#', '.'],
        ['.', '#', '.', '.', '.', '.', '.'],
        ['.', '#', '.', '#', '#', '#', '#'],
        ['.', '#', '.', '.', '.', '.', '.'],
        ['.', '#', '#', '#', '#', '#', '.'],
        ['.', '.', '.', '.', '.', '.', 'E']
    ])
    trouve_dfs, chemin_dfs, vis_dfs, _ = lab_boucle.res_dfs()
    trouve_bfs, chemin_bfs, vis_bfs, _ = lab_boucle.res_bfs()

    assert trouve_dfs is True and trouve_bfs is True
    verifier_validite_chemin(lab_boucle, chemin_dfs)
    verifier_validite_chemin(lab_boucle, chemin_bfs)
    # Propriété fondamentale : BFS trouve toujours un chemin plus court ou égal à DFS
    assert len(chemin_bfs) <= len(chemin_dfs), "BFS doit trouver un chemin <= DFS"
    print(f"[OK] Résolution avec boucles (BFS={len(chemin_bfs)} cases <= DFS={len(chemin_dfs)} cases)")

    # 4. Test sur labyrinthe impossible
    lab_impossible = Labyrinthe([
        ['S', '.', '#'],
        ['.', '#', '#'],
        ['#', '#', 'E']
    ])
    assert lab_impossible.res_dfs()[:2] == (False, [])
    assert lab_impossible.res_bfs()[:2] == (False, [])
    print("[OK] Détection des labyrinthes sans solution")

    # 5. Test de la génération aléatoire (10 générations successives)
    for _ in range(10):
        lab_gen = lab1.generer_labyrinthe(15, 15)
        assert lab_gen.entree is not None and lab_gen.sortie is not None
        ok_dfs, ch_dfs, _, _ = lab_gen.res_dfs()
        ok_bfs, ch_bfs, _, _ = lab_gen.res_bfs()
        assert ok_dfs and ok_bfs, "Un labyrinthe généré doit toujours avoir une solution"
        verifier_validite_chemin(lab_gen, ch_dfs)
        verifier_validite_chemin(lab_gen, ch_bfs)
        # Dans un labyrinthe parfait (sans boucle), le chemin est unique : longueur identique
        assert len(ch_dfs) == len(ch_bfs)
    print("[OK] Génération aléatoire (10 labyrinthes générés et résolus avec succès)")
    print("--- TOUS LES TESTS SONT PASSÉS ! ---\n")

def lancer_experimentations():
    print("--- EXPÉRIMENTATIONS (DFS vs BFS) ---")
    print(f"{'Taille':<10} | {'Algo':<5} | {'Chemin':<8} | {'Visitées':<10} | {'Temps (ms)':<10}")
    print("-" * 55)
    modele_base = Labyrinthe([['S', '.', 'E']])

    for taille in [11, 21, 31, 41]:
        lab = modele_base.generer_labyrinthe(taille, taille)

        t0 = time.perf_counter()
        _, ch_dfs, vis_dfs, _ = lab.res_dfs()
        t_dfs = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        _, ch_bfs, vis_bfs, _ = lab.res_bfs()
        t_bfs = (time.perf_counter() - t0) * 1000

        print(f"{taille}x{taille:<6} | {'DFS':<5} | {len(ch_dfs):<8} | {vis_dfs:<10} | {t_dfs:.3f}")
        print(f"{taille}x{taille:<6} | {'BFS':<5} | {len(ch_bfs):<8} | {vis_bfs:<10} | {t_bfs:.3f}")
        print("-" * 55)

if __name__ == "__main__":
    lancer_tests()
    lancer_experimentations()