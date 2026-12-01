from sae.sae import *

if __name__ == "__main__":
    racine = tk.Tk()
    app = Interface(racine, [l1, l2, l3, l4])
    racine.mainloop()
