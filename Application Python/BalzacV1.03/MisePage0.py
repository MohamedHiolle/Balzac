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
from Fonction_I2C import I2C_Voyant_NbCasier
import pygame

BLACK = (0,0,0)

# Constante
PrixVide = 0
PrixPlein = 1
Selectionner = 2
ClickCollectVide = 3
ClickCollectPlein = 4
Remplissage = 10

#*****************************************************************************
#*****************************************************************************
# Mise a jour de la page 0, page d'accueil
#*****************************************************************************
#*****************************************************************************
def MisePage0(Fprincipale, Page0, Etat, NbCasier, bus, Statut, CodeCasier):
    Fprincipale.blit(Page0, (0, 0))    
    for i in range (0,NbCasier):
        if Statut[i] == Selectionner:
            Statut[i] = PrixPlein
        if Statut[i] == Remplissage:
            if CodeCasier[i] != "":
                Statut[i] = ClickCollectVide
            else:
                Statut[i] = PrixVide
    I2C_Voyant_NbCasier(NbCasier, Statut, bus)
    CodeSaisiExploitant = ""
    PrixTotal = 0.0
    for i in range (0,NbCasier):
        Etat[i] = 0
  
    return PrixTotal, CodeSaisiExploitant, Etat, Statut
