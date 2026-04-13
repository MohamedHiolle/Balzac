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
import pygame, os, json

rep_Parametre = "/home/pi/BalzacV1/Parametre/"

GREEN = (0,255,0)
RED = (255,0,0)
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
# lit le Fichier d'affichage des actionneurs (Actionneur.Json)
    with open(rep_Parametre + 'reseau.json','r') as infile:
        Donnees = json.load(infile)
    infile.close ()
    operateur = Donnees.get("Operateur")
    rssi = Donnees.get("RSSI")

    
    Fprincipale.blit(Page0, (0, 0))
    #result = os.popen('ip neigh').read()
    #font = pygame.font.Font(None, 22)
    #if (result):
        #text_rotate1 = pygame.transform.rotate(font.render('TPE',True,BLACK), -90)
    #else:
        #text_rotate1 = pygame.transform.rotate(font.render('no TPE',True,RED), -90)
    #Fprincipale.blit(text_rotate1,(10,10))

# affichage rĂŠseau
    #font = pygame.font.Font(None, 22)
    #text = 'Op : ' + operateur[12:-3] + ' sgl : ' + rssi[6:]
    #text_rotate1 = pygame.transform.rotate(font.render(text,True,BLACK), -90)
    #Fprincipale.blit(text_rotate1,(10,350))
    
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
