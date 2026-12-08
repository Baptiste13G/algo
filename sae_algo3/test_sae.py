import time
from sae.sae import Labyrinthe

def verifier_chemin(lab, chemin):
    """Vérifie que le chemin part de S, arrive à E et ne traverse pas de mur."""
    assert len(chemin) > 0
    assert chemin[0] == lab.entree
    assert chemin[-1] == lab.sortie
    for i in range(len(chemin)):
        l, c = chemin[i]
        assert lab.est_valide(l, c)
        if i > 0:
            pl, pc = chemin[i - 1]
            # Deux cases consécutives doivent être voisines (écart de 1)
            assert abs(l - pl) + abs(c - pc) == 1

def tests_unitaires():
    print("Tests unitaires...")

    # Grilles invalides (sans S, sans E, ou pas rectangulaire)
    grilles_fausses = [
        [['.', '.', 'E']],
        [['S', '.', '.']],
        [['S', '.'], ['E']]
    ]
    for g in grilles_fausses:
        try:
            Labyrinthe(g)
            assert False
        except ValueError:
            pass
    print("Test grilles invalides : OK")

    # Méthodes de base
    lab1 = Labyrinthe([
        ['S', '.', '#'],
        ['#', '.', '.'],
        ['#', '#', 'E']
    ])
    assert lab1.trouver_entree() == (0, 0)
    assert lab1.trouver_sortie() == (2, 2)
    assert lab1.est_valide(0, 1) is True
    assert lab1.est_valide(0, 2) is False
    assert lab1.est_valide(-1, 0) is False
    assert lab1.est_valide(3, 0) is False
    print("Test méthodes de base : OK")

    # Labyrinthe avec plusieurs chemins (BFS doit être plus court ou égal au DFS)
    lab_boucle = Labyrinthe([
        ['S', '.', '.', '.', '.', '.', '.'],
        ['.', '#', '#', '#', '#', '#', '.'],
        ['.', '#', '.', '.', '.', '.', '.'],
        ['.', '#', '.', '#', '#', '#', '#'],
        ['.', '#', '.', '.', '.', '.', '.'],
        ['.', '#', '#', '#', '#', '#', '.'],
        ['.', '.', '.', '.', '.', '.', 'E']
    ])
    ok_dfs, ch_dfs, _, _ = lab_boucle.res_dfs()
    ok_bfs, ch_bfs, _, _ = lab_boucle.res_bfs()

    assert ok_dfs and ok_bfs
    verifier_chemin(lab_boucle, ch_dfs)
    verifier_chemin(lab_boucle, ch_bfs)
    assert len(ch_bfs) <= len(ch_dfs)
    print(f"Test boucles (BFS={len(ch_bfs)}, DFS={len(ch_dfs)}) : OK")

    # Labyrinthe bloqué sans sortie accessible
    lab_bloque = Labyrinthe([
        ['S', '.', '#'],
        ['.', '#', '#'],
        ['#', '#', 'E']
    ])
    assert lab_bloque.res_dfs()[:2] == (False, [])
    assert lab_bloque.res_bfs()[:2] == (False, [])
    print("Test labyrinthe sans solution : OK")

    # Génération aléatoire
    for _ in range(10):
        lab_gen = lab1.generer_labyrinthe(15, 15)
        assert lab_gen.entree is not None and lab_gen.sortie is not None
        ok_dfs, ch_dfs, _, _ = lab_gen.res_dfs()
        ok_bfs, ch_bfs, _, _ = lab_gen.res_bfs()
        assert ok_dfs and ok_bfs
        verifier_chemin(lab_gen, ch_dfs)
        verifier_chemin(lab_gen, ch_bfs)
        assert len(ch_dfs) == len(ch_bfs)
    print("Test génération aléatoire : OK\n")

def tests_temps():
    print("Comparaison DFS / BFS sur différentes tailles :")
    base = Labyrinthe([['S', '.', 'E']])

    for taille in [11, 21, 31, 41]:
        lab = base.generer_labyrinthe(taille, taille)

        t0 = time.perf_counter()
        _, ch_dfs, vis_dfs, _ = lab.res_dfs()
        t_dfs = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        _, ch_bfs, vis_bfs, _ = lab.res_bfs()
        t_bfs = (time.perf_counter() - t0) * 1000

        print(f"Taille {taille}x{taille} -> DFS : chemin={len(ch_dfs)}, visites={vis_dfs}, temps={t_dfs:.3f} ms | BFS : chemin={len(ch_bfs)}, visites={vis_bfs}, temps={t_bfs:.3f} ms")

if __name__ == "__main__":
    tests_unitaires()
    tests_temps()