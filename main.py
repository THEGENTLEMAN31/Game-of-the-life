from Classes import Grille
import time


def effacer_ecran():
    print("\u001B[H\u001B[J")


def main():
    ma_grille = Grille(20, 30) 
    #ma_grille.set_matrix() 
    ma_grille.remplir_alea(55)
    ma_grille.set_voisins()
    while True:
        effacer_ecran()
        print(ma_grille)  
        print("\n")
        time.sleep(0.5)
        ma_grille.jeu()   
        ma_grille.actualise()  


main()
