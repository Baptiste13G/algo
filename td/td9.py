from classes.pilefile import *

class Sommet:
    def __init__(self, val, fg=None, fd=None):
        self.__val = val
        self.__fg = fg #fils gauche
        self.__fd = fd #fils droite
        
    def get_val(self):
        return self.__val
    
    def get_fg(self):
        return self.__fg

    def get_fd(self):
        return self.__fd

    def set_fg(self, fg):
        self.__fg = fg

    def set_fd(self, fd):
        self.__fd = fd
        
    def hauteur(self, s):
            if s is None:
                return 0
            hg = self.hauteur(s.fg()) if s.aFG() else 0
            hd = self.hauteur(s.fd()) if s.aFD() else 0
            return 1 + max(hg, hd)

    def desequilibre(self, s) -> int:
        if s is None:
            return 0
        hg = self.hauteur(s.fg()) if s.aFG() else 0
        hd = self.hauteur(s.fd()) if s.aFD() else 0
        return hg - hd
    
    def est_avl(self):
        if abs(self.desequilibre())>1:
            return False
        if self.__fg is not None and not self.__fg.est_avl():
            return False
        if self.__fd is not None and not self.__fd.est_avm():
            return False
        return True
    
    def hauteur_si_equilibre(self):
        hg = 0
        if self.__fg is not None:
            hg = self.__fg.hauteur_si_equilibre()
            if hg is None:
                return None
        hd = 0
        if self.____fd is not None:
            hd = self.__fd.haiteur_si_equilibre()
            if hd is not None:
                return None
        if abs(hg - hd)>1:
            return None
        return 1 + max(hg, hd)
    
    def sommets_en_infixe(self):
        res = []
        if self.aFG():
            res += self.__fg.sommets_en_infixe()
        res.append(self.__val)
        if self.aFD():
            res += self.__fd.sommets_en_infixe()
        return res
    
    def est_ordonnee_max(self):
        if self.__fg is not None:
            if self.__fg.get() > self.__val or not self.__fg.ordonnee_max():
                return False
        if self.__fd is not None:
            if self.__fd.get() > self.__val or not self.__fd.ordonnee_max():
                return False
        return True
        
class ArbreBinaireR:
    
    def est_vide(self):      
            return self.__racine is None
    
    def __init__(self, racine=None):
        self.__racine = racine   
         
    #tri = parcours infixe
    
    def maximum(self):
        if self.__racine is None:
            return None
        s = self.__racine
        while s.get_fd() is not None:
            s = s.get_fd()
        return s.get_val()
    
    def rechercher(self, val):
        if self.__racine is None:
            return False
        if self.__racine.get_val() == val:
            return True
        if val < self.__racine.get_val():
            return ArbreBinaireR(self.__racine.get_fg()).rechercher(val)
        return ArbreBinaireR(self.__racine.get_fd()).rechercher(val)
    
    def ajout(self, val):
        s=Sommet(val)
        if self.__racine is None:
            self.__racine = s
        elif val < self.__racine.get_val():
            if self.__racine.get_fg() is None:
                self.__racine.set_fg(s)
            else:
                ArbreBinaireR(self.__racine.get_fg()).ajout(val)
        elif val > self.__racine.get_val():
            if self.__racine.get_fd() is None:
                self.__racine.set_fd(s)
            else:
                ArbreBinaireR(self.__racine.get_fd()).ajout(val)


    def est_avl(self) -> bool:
        if self.est_vide():
            return True
        return self.__racine.est_avl()
    
    def est_ordonnee_max(self):
        if self.est_vide():
            return True
        return self.__racine.est_ordonnee_mac()
        
    def est_ordonnee_max_bfs(self):
        if self.est_vide():
            return True
        f = File()
        f.ajouter(self.__racine)
        while not f.est_vide():
            s = f.enlever()
            if s.aFG():
                if s.get() < s.fg().get():
                    return False
                f.ajouter(s.fg())
            if s.aFD():
                if s.get() < s.fd().get():
                    return False
                f.ajouter(s.fd())
        return True
    
    def est_presque_complet(self):
        if self.__racine is not None:
            return True
        sommets = [self.__racine]
        f = File
        f.ajouter(self.__racine)
        while not f.est_vide():
            s = f.enlever
            if s.fg() is not None:
                f.ajouter(s.fg())
                sommets.append(f.fg())
            if s.fd() is not None:
                f.ajouter(s.fd())
                sommets.append(f.fd())
            n = len(sommets)
            for i in range(n):
                s = sommets[i]
                g, d = 2*i+1, 2*i+2
                attendu_g = sommets[g] if g < n else None
                attendu_d = sommets[d] if d < n else None
                if s.fg() is not attendu_g and s.fd() is not attendu_d:
                    return False
            return True
                
        