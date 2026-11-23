class Sommet:
    def __init__(self, val, fg=None, fd=None):
        self.__val = val
        self.__fg = fg #fils gauche
        self.__fd = fd #fils droite
        
    def aFD(self):
        return self.__fd is not None
    
    def aFG(self):
        return self.__fg is not None
    
    def estFeuille(self):
        if self.__fd is None and self.__fg is None:
            return True
        return False
        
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
        
    def supprime_rec(self, val):
        if val < self.__val:
            if self.aFG():
                self.__fg = self.__fg.supprime_rec(val)
            return self
        elif val > self.__val:
            if self.aFD():
                self.__fd = self.__fd.supprime_rec(val)
            return self
        else:
            #Cas 1 c'est une feuille
            if self.estFeuille():
                return None
            #Cas 2 
            elif self.aFD():
                #Le successeur n'est pas directement le fils droit
                if self.__fd.aFG():
                    succ = self.__fd
                    while succ.aFG():
                        succ = succ.__fg
                    self.__val = succ.__val
                    self.__fd = self.__fd.supprime_rec(succ.__val)
                #Le fils droit est directement le successeur
                else :
                    self.__val = self.__fd.__val
                    self.__fd = self.__fd.__fd
            #Cas 3 uniquement un fils gauche
            else:
                self.__val = self.__fg.__val
                self.__fg = self.__fg.__fg
                self.__fd = self.__fg.__fd
        return self
    
    def sommets_en_infixe(self):
        res = []
        if self.aFG():
            res += self.__fg.sommets_en_infixe()
        res.append(self.__val)
        if self.aFD():
            res += self.__fd.sommets_en_infixe()
        return res
        
class ArbreBinaireR:
    
    def __init__(self, racine=None):
        self.__racine = racine
        
    def est_vide(self):
        return self.__racine is None
    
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
    
    def supprime(self, val):
        if self.est_vide():
            return
        if self.rechercher(val):
            self.__racine = self.__racine.supprime_rec(val)
        
    def estABR(self):
        if self.est_vide():
            return True
        liste = self.__racine.sommets_en_infixe()
        return all(liste[i] < liste[i+1] for i in range(len(liste)-1))
    
