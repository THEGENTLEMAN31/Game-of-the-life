import random
#cellule
class Cellule :
    def __init__(self , actuel=False,futur=False,voisins=None):
        self.actuel =actuel 
        self.futur =futur
        self.voisins=voisins if voisins is not None  else []

    def __str__(self):
        if self.actuel :
            return "X"
        else:
            return "-"

    def est_vivant(self ):
        return self.actuel
    
    def set_voisins(self,voisins):
        self.voisins=voisins

        
    def get_voisins(self):
        return self.voisins
    
    def naitre(self):
        self.futur=True
        
    
    def mourir(self):
        self.futur=False

    def basculer(self):
        self.actuel=self.futur
    
    def calcule_etat_futur(self):
        nb_voisins= 0
        for i in self.get_voisins():
            if i.est_vivant():
                nb_voisins=nb_voisins+1
        
        if self.actuel :
            if nb_voisins in [2,3]:
                self.naitre()
            else :
                self.mourir()
        else:
            if nb_voisins ==3:
                self.naitre()

#classe grille

class Grille :
    def __init__(self,largeur,hauteur, ):
        self.largeur = largeur
        self.hauteur = hauteur
        self.matrix = None
        self.set_matrix()    

    def set_matrix(self):
        self.matrix=[]
        for i in range(self.hauteur):
            ligne =[]
            for j in range(0 ,self.largeur):
                ligne.append(Cellule())
                self.matrix.append(ligne)

    def dans_grille(self,i,j):
        if i in range (self.hauteur)and j in range (self.largeur):
            return True
        else:
            return False 
        
    def set_cell_xy(self , i, j):
        if self.dans_grille(i,j) :
            self.matrix[i][j]=Cellule()
        else :
            pass
    
    def get_cell_xy(self,i,j):
        if self.dans_grille(i,j) :
            return self.matrix[i][j]
        else:
            return None
        
    def  get_largeur(self):
        return self.largeur
    
    def get_hauteur(self):
        return self.hauteur
    
    @staticmethod
    def est_voisin(i, j, x, y):
        if abs(x-i)<=1 and abs(y-j)<=1 and (x,y)!=(i,j):
            return True
        else:
            return False
        
    def get_voisins(self, i, j):
        voisins=[]
        for x in range(i-1 , i+2):
            for y in range(j-1,j+2):
                if self.dans_grille(x,y) and (x,y) !=(i,j):
                    voisins.append(self.matrix[x][y])

        return voisins
    #  je me suis arreter a ce niveau
    def set_voisins(self):
        for i in range(self.hauteur):
            for j in range(self.largeur):
                voisins = self.get_voisins(i, j)  # ← récupérer AVEC coordonnées
                self.matrix[i][j].set_voisins(voisins)

    def __str__(self):
        resultat = ""
        for i in range(self.hauteur):
            for j in range(self.largeur):
                resultat += str(self.matrix[i][j])  # "X" ou "-"
            resultat += "\n"
        return resultat


    def remplir_alea(self, taux):
        for i in range(self.hauteur):
            for j in range(self.largeur):
                if random.randint(0, 100) < taux:
                    self.matrix[i][j].naitre()
                    self.matrix[i][j].basculer()  # pour que actuel = True
                # sinon, reste morte (déjà False par défaut)
        
#le jeu
    def jeu(self):
        for i in range(self.hauteur):
            for j in range(self.largeur):
                self.matrix[i][j].calcule_etat_futur()
        
    def actualise(self):
        for i in range(self.hauteur):
            for j in range(self.largeur):
                self.matrix[i][j].basculer()
        

     