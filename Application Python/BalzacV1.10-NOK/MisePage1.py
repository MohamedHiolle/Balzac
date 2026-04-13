#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: MisePage0.py     
#      
# Date:            22/04/2025
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/04/2025           Original        1.00.00
# ********************************************************************
import pygame

# Variable pour les couleurs des casiers l'offset de position + taille
GREEN = (0,255,0)
GREY = (200,200,200)
WHITE = (255,255,255)
BLACK = (0,0,0)

# Constante
PrixVide = 0
PrixPlein = 1
Selectionner = 2
ClickCollectVide = 3
ClickCollectPlein = 4
Remplissage = 10
PanneCasier = 20

TempoBobine = 20
BipSelection = 50
BipOuverture = 200
RASPayement = 0
DemandePayement = 1
PayementAutorise = 2
PayementNonAutorise = 3
ValiderPayement = 4
AnnulerPayement = 5

#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 1, page écran de vente
#*****************************************************************************
#*****************************************************************************
def MisePage1(Fprincipale, Page1, numero, NbCasier, Statut, Prix, PrixTotal, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Disable):
  
    ObjetPage = 1
    CasierVide = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Gris.png").convert()
    CasierVide = pygame.transform.scale(CasierVide, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierPlein = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Noir.png").convert()
    CasierPlein = pygame.transform.scale(CasierPlein, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierSelect = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Rouge.png").convert()
    CasierSelect = pygame.transform.scale(CasierSelect, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierPanne = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_HS.png").convert()
    CasierPanne = pygame.transform.scale(CasierPanne, (Objet_L[ObjetPage], Objet_H[ObjetPage]))

    Fprincipale.blit(Page1,(0,0))
    if numero != "rien":
        if numero < 0 :
            PrixTotal -= float(Prix[(-1)-numero])
        else:
            PrixTotal += float(Prix[numero-1])
    font = pygame.font.Font(None, 50)
    text = str(PrixTotal) + "0€"
    text_surface1 = font.render(text, True, WHITE)
    text_rotate1 = pygame.transform.rotate(text_surface1, -90) 
    text_position1 = (45,220)
    Fprincipale.blit(text_rotate1,text_position1)
# Affiche les casiers
    for i in range (0,NbCasier):
        if Disable[i+ObjetPage] == 1:
            Fprincipale.blit(CasierPanne, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
        else:
            if (((Statut[i] == PrixPlein) or (Statut[i] == Selectionner)) and (float(Prix[i]) != 0)):
                if Statut[i] == PrixPlein:
                    Fprincipale.blit(CasierPlein, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
                if Statut[i] == Selectionner:
                    Fprincipale.blit(CasierSelect, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
                font = pygame.font.Font(None, Taille)
                text = str(float(Prix[i])) + "0€"
                text_surface1 = font.render(text,True,BLACK)
                text_rotate1 = pygame.transform.rotate(text_surface1, -90)
                Fprincipale.blit(text_rotate1,(Objet_X[i+ObjetPage]+Offset_x,Objet_Y[i+ObjetPage]+Offset_y,Objet_L[i+ObjetPage],Objet_H[i+ObjetPage])) 
            else:
                Fprincipale.blit(CasierVide, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
# afficher le numero de casier           
        font = pygame.font.Font(None, Taille)
        text_surface = font.render(str(i+1), True, WHITE)
        text_rotate = pygame.transform.rotate(text_surface, -90) 
        text_position = (Objet_X[i+ObjetPage] + int(Objet_L[ObjetPage] * 0.68), Objet_Y[i+ObjetPage] + 12)
        Fprincipale.blit(text_rotate,text_position)
    
    return PrixTotal
