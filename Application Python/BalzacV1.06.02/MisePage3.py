#!/usr/bin/python3
# -*-coding: UTF-8 -*-
#********************************************************************
# FileName: MisePage3.py     
#      
# Date:            22/04/2025
# Company:         RHEA Electronique
# Author           Date                 Comment         Version
# PG               22/04/2025           Original        1.00.00
# ********************************************************************
from Fonction_I2C import I2C_Voyant_NbCasier
import pygame

WHITE = (255,255,255)
tStatut = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]

# Constante
Vide = 0
PrixVide = 0
Plein = 1
PrixPlein = 1
Selectionner = 2
ClickCollectVide = 3
ClickCollectPlein = 4
Remplissage = 10
PanneCasier = 20

#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 3, page ouverture des casiers par l'exploitant
#*****************************************************************************
#*****************************************************************************
def MisePage3(Fprincipale, Page3, NbCasier, bus, Objet_X, Objet_Y, Objet_L, Objet_H, Taille, Prix, CodeCasier, Statut):

    ObjetPage = 1
    CasierVide = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Gris.png").convert()
    CasierVide = pygame.transform.scale(CasierVide, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierPlein = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Noir.png").convert()
    CasierPlein = pygame.transform.scale(CasierPlein, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierSelect = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Rouge.png").convert()
    CasierSelect = pygame.transform.scale(CasierSelect, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierCC = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_Vert.png").convert()
    CasierCC = pygame.transform.scale(CasierCC, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
    CasierPanne = pygame.image.load ("/home/pi/BalzacV1/Image/Case_" + str(NbCasier) + "_HS.png").convert()
    CasierPanne = pygame.transform.scale(CasierPanne, (Objet_L[ObjetPage], Objet_H[ObjetPage]))
  

    Fprincipale.blit(Page3,(0,0))
    for i in range (0,NbCasier):
        if Statut[i] == PrixVide:
            tStatut[i] = Vide
        elif Statut[i] == PrixPlein:
            tStatut[i] = Plein
        elif Statut[i] == Remplissage:
            tStatut[i] = Selectionner
        elif Statut[i] == ClickCollectVide:
             tStatut[i] = Vide
        elif Statut[i] == ClickCollectPlein:
             tStatut[i] = Plein
    I2C_Voyant_NbCasier(NbCasier, tStatut, bus)
    for i in range (0,NbCasier):
        if Statut[i] == PanneCasier:
            Fprincipale.blit(CasierPanne, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
        else:
            if Statut[i] == PrixPlein:
                Fprincipale.blit(CasierPlein, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
            elif Statut[i] == ClickCollectPlein:
                Fprincipale.blit(CasierCC, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
            else:
                Fprincipale.blit(CasierVide, (Objet_X[i+ObjetPage], Objet_Y[i+ObjetPage]))
# afficher le numero de casier           
        font = pygame.font.Font(None, Taille)
        text_surface = font.render(str(i+1), True, WHITE)
        text_rotate = pygame.transform.rotate(text_surface, -90) 
        text_position = (Objet_X[i+ObjetPage] + int(Objet_L[ObjetPage] * 0.7), Objet_Y[i+ObjetPage] + 15)
        Fprincipale.blit(text_rotate,text_position)
    
    return

