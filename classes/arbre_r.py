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
        
class ArbreBinaireR:
    
    def __init__(self, racine=None):
        self.__racine = racine
    
    def rechercher(self, val):
        pass
    
    def ajout(self, val):
        pass
    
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
    