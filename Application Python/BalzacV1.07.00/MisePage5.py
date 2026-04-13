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
from Fonction_I2C import I2C_Ecrit_Tab_8bits
import pygame

BLACK = (0,0,0)
WHITE = (255,255,255)
PanneCasier = 20

I2C_Voyant = 35
I2C_Voyant1 = 36
I2C_Voyant2 = 37


#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 5, page renseignement des prix par l'exploitant
#*****************************************************************************
#*****************************************************************************
def MisePage5(Fprincipale, bus, Page5, NbCasier, Objet_X, Objet_Y, Objet_L, Objet_H, Offset_x, Offset_y, Taille, Prix, Statut):

    ObjetPage = 1
    CasierPlein = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Noir.png").convert()
    CasierPlein = pygame.transform.scale(CasierPlein, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierPanne = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_HS.png").convert()
    CasierPanne = pygame.transform.scale(CasierPanne, (Objet_L[ObjetPage], Objet_H[ObjetPage]))

    Fprincipale.blit(Page5,(0,0))
    Var = [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
    I2C_Ecrit_Tab_8bits(Var, I2C_Voyant, bus)
    if NbCasier > 17:
        I2C_Ecrit_Tab_8bits(Var, I2C_Voyant1, bus)
    if NbCasier > 34:
        I2C_Ecrit_Tab_8bits(Var, I2C_Voyant2, bus)
        
    for i in range (0,NbCasier):
        if Statut[i] == PanneCasier:
            Fprincipale.blit(CasierPanne, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
        else:
            Fprincipale.blit(CasierPlein, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
            if float(Prix[i]) > 0:
                font = pygame.font.Font(None, Taille)
                text = str(float(Prix[i])) + "0€"
                text_surface1 = font.render(text,True,BLACK)
                text_rotate1 = pygame.transform.rotate(text_surface1, -90)
                Fprincipale.blit(text_rotate1,(Objet_X[i+ObjetPage]+Offset_x,Objet_Y[i+ObjetPage]+Offset_y,Objet_L[i+ObjetPage],Objet_H[i+ObjetPage]))
# afficher le numero de casier           
        font = pygame.font.Font(None, Taille)
        text_surface = font.render(str(i+1), True, WHITE)
        text_rotate = pygame.transform.rotate(text_surface, -90) 
        text_position = (Objet_X[i+ObjetPage] + int(Objet_L[ObjetPage] * 0.7), Objet_Y[i+ObjetPage] + 15)
        Fprincipale.blit(text_rotate,text_position)
            
    return

